#!/usr/bin/env python3
"""Discover all form fields for each work type and show distinct fields.

Usage:
    python discover_fields.py              # Discover fields for ALL work types
    python discover_fields.py TPD          # Discover fields for a specific work type
    python discover_fields.py "WCC/OCC"    # Use quotes for types with special chars
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
import sys

FORM_URL = "https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA"
ALL_WORK_TYPES = ["TPD", "WCC", "WCC/OCC", "MVA", "PIPA"]


def collect_fields(driver):
    """Collect all named form fields with display name, data type, order, and required status."""
    fields = {}
    order_counter = 0

    # Build label map: element id/name -> label text + required flag
    label_map = {}
    required_ids = set()

    for label_el in driver.find_elements(By.TAG_NAME, "label"):
        for_attr = label_el.get_attribute("for") or ""
        full_text = label_el.text.strip()
        label_text = full_text.rstrip("*").strip()
        is_req = full_text.endswith("*") or any(
            s.text.strip() == "*" for s in label_el.find_elements(By.TAG_NAME, "span")
        )
        if for_attr and label_text:
            label_map[for_attr] = label_text
            if is_req:
                required_ids.add(for_attr)
        try:
            child = label_el.find_element(By.CSS_SELECTOR, "input, select, textarea")
            child_name = child.get_attribute("name") or ""
            if child_name and label_text:
                label_map[child_name] = label_text
                if is_req:
                    required_ids.add(child_name)
        except Exception:
            pass

    for legend in driver.find_elements(By.TAG_NAME, "legend"):
        try:
            fieldset = legend.find_element(By.XPATH, "./..")
            full_text = legend.text.strip()
            legend_text = full_text.rstrip("*").strip()
            is_req = full_text.endswith("*")
            for inp in fieldset.find_elements(By.CSS_SELECTOR, "input, select, textarea"):
                inp_name = inp.get_attribute("name") or ""
                if inp_name and legend_text:
                    label_map[inp_name] = legend_text
                    if is_req:
                        required_ids.add(inp_name)
        except Exception:
            pass

    # Simple scan of ALL form elements on the page (the original approach that works)
    for tag in ("input", "select", "textarea"):
        for el in driver.find_elements(By.TAG_NAME, tag):
            name = el.get_attribute("name") or ""
            if not name or name == "hs_context":
                continue
            type_ = el.get_attribute("type") or tag
            placeholder = el.get_attribute("placeholder") or ""
            el_id = el.get_attribute("id") or ""

            # Display name: label > placeholder > raw name
            display_name = label_map.get(el_id) or label_map.get(name) or placeholder or name

            # Data type
            if tag == "select":
                data_type = "dropdown"
            elif tag == "textarea":
                data_type = "textarea"
            elif type_ in ("checkbox", "radio", "email", "number", "date", "hidden"):
                data_type = type_
            elif type_ == "tel":
                data_type = "phone"
            else:
                data_type = "text"

            # Required
            required = (
                el.get_attribute("required") is not None
                or el.get_attribute("aria-required") == "true"
                or name in required_ids
                or el_id in required_ids
            )

            # Collect options for select dropdowns
            options_list = []
            if tag == "select":
                for opt_el in el.find_elements(By.TAG_NAME, "option"):
                    val = opt_el.get_attribute("value") or ""
                    txt = opt_el.text.strip()
                    if val:  # skip empty placeholder options
                        options_list.append(txt or val)

            # Collect option label for checkbox/radio from its sibling <span> or parent <label>
            option_label = ""
            if type_ in ("checkbox", "radio"):
                try:
                    parent = el.find_element(By.XPATH, "./..")
                    spans = parent.find_elements(By.TAG_NAME, "span")
                    for sp in spans:
                        sp_text = sp.text.strip()
                        if sp_text and sp_text != "*":
                            option_label = sp_text
                            break
                    if not option_label:
                        option_label = parent.text.strip()
                except Exception:
                    option_label = el.get_attribute("value") or ""

            if name in fields:
                if type_ in ("checkbox", "radio"):
                    fields[name]["option_count"] += 1
                    if option_label:
                        fields[name]["options"].append(option_label)
            else:
                order_counter += 1
                opts = options_list if tag == "select" else ([option_label] if option_label else [])
                fields[name] = {
                    "display_name": display_name,
                    "data_type": data_type,
                    "order": order_counter,
                    "required": required,
                    "option_count": 1,
                    "options": opts,
                    "placeholder": placeholder,
                }
    return fields


def select_work_type(driver, work_type):
    """Select a work type from the dropdown, reloading the page first."""
    driver.get(FORM_URL)
    WebDriverWait(driver, 10).until(
        EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
    )
    time.sleep(1)

    # Click dropdown trigger (the visible input before hidden work_type input)
    all_inputs = driver.find_elements(By.CSS_SELECTOR, "input")
    for idx, inp in enumerate(all_inputs):
        if inp.get_attribute("name") == "0-1/work_type" and idx > 0:
            all_inputs[idx - 1].click()
            break
    time.sleep(1)

    # Select matching option
    options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
    for opt in options:
        if opt.text.strip() == work_type:
            opt.click()
            print(f"  Selected: {work_type}")
            break
    else:
        # Try search fallback
        try:
            search_input = driver.find_element(By.CSS_SELECTOR, "input[aria-label='Search'], input[placeholder='Search']")
            search_input.clear()
            search_input.send_keys(work_type)
            time.sleep(0.5)
            options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
            for opt in options:
                if work_type in opt.text.strip():
                    opt.click()
                    print(f"  Selected via search: {work_type}")
                    break
        except Exception:
            print(f"  WARNING: Could not select {work_type}")
            return False

    time.sleep(3)
    return True


# ── Parse CLI arguments ───────────────────────────────────────────────────────
if len(sys.argv) > 1:
    requested = sys.argv[1].strip()
    if requested.upper() not in [wt.upper() for wt in ALL_WORK_TYPES]:
        print(f"ERROR: Unknown work type '{requested}'")
        print(f"Available types: {', '.join(ALL_WORK_TYPES)}")
        sys.exit(1)
    WORK_TYPES = [wt for wt in ALL_WORK_TYPES if wt.upper() == requested.upper()]
    print(f"Mode: single work type -> {WORK_TYPES[0]}")
else:
    WORK_TYPES = ALL_WORK_TYPES
    print(f"Mode: all work types -> {', '.join(WORK_TYPES)}")

# ── Main ──────────────────────────────────────────────────────────────────────
all_type_fields = {}

driver = webdriver.Chrome()
try:
    for wt in WORK_TYPES:
        print(f"\n> Discovering fields for: {wt}")
        if select_work_type(driver, wt):
            all_type_fields[wt] = collect_fields(driver)
            print(f"  Found {len(all_type_fields[wt])} fields")
        else:
            all_type_fields[wt] = {}
finally:
    driver.quit()


def print_field(name, info, indent="  "):
    """Pretty-print a single field's metadata."""
    dn = info.get("display_name", "")
    dt = info.get("data_type", "?")
    order = info.get("order", "?")
    req = "REQUIRED" if info.get("required") else "optional"
    opts = info.get("option_count", 1)
    options = info.get("options", [])
    suffix = f" ({opts} options)" if dt in ("checkbox", "radio") and opts > 1 else ""
    print(f"{indent}#{order:<3} {name}")
    print(f"{indent}     display: {dn}")
    print(f"{indent}     type:    {dt}{suffix}")
    print(f"{indent}     status:  {req}")
    if options:
        print(f"{indent}     options: {', '.join(options)}")
    print()


# ── Compute common vs distinct fields ────────────────────────────────────────
all_field_names = set()
for fields in all_type_fields.values():
    all_field_names.update(fields.keys())

common_fields = set(all_field_names)
for fields in all_type_fields.values():
    common_fields &= set(fields.keys())

# ── Output ───────────────────────────────────────────────────────────────────

if len(WORK_TYPES) == 1:
    wt = WORK_TYPES[0]
    fields = all_type_fields.get(wt, {})
    sorted_fields = sorted(fields.items(), key=lambda kv: kv[1].get("order", 0))
    print(f"\n{'='*80}")
    print(f"FIELDS FOR: {wt}  ({len(fields)} fields)")
    print(f"{'='*80}")
    for name, info in sorted_fields:
        print_field(name, info)
else:
    print(f"\n{'='*80}")
    print(f"COMMON FIELDS (present in ALL {len(WORK_TYPES)} work types)")
    print(f"{'='*80}")
    ref = all_type_fields[WORK_TYPES[0]]
    for name in sorted(common_fields):
        info = ref.get(name, {})
        print_field(name, info)

    for wt in WORK_TYPES:
        unique = set(all_type_fields[wt].keys()) - common_fields
        sorted_unique = sorted(unique, key=lambda n: all_type_fields[wt][n].get("order", 0))
        print(f"\n{'='*80}")
        print(f"DISTINCT FIELDS ONLY IN: {wt}  ({len(unique)} fields)")
        print(f"{'='*80}")
        for name in sorted_unique:
            info = all_type_fields[wt][name]
            print_field(name, info)

    print(f"\n{'='*80}")
    print(f"FIELD PRESENCE MATRIX")
    print(f"{'='*80}")
    header = f"{'Field':50s} | " + " | ".join(f"{wt:8s}" for wt in WORK_TYPES)
    print(header)
    print("-" * len(header))
    for name in sorted(all_field_names):
        if name in common_fields:
            continue
        row = f"{name:50s} | "
        for wt in WORK_TYPES:
            present = "Y" if name in all_type_fields[wt] else " "
            row += f"{present:^8s} | "
        print(row)

# ── JSON Export ───────────────────────────────────────────────────────────────
output = {}
for wt in WORK_TYPES:
    flds = all_type_fields.get(wt, {})
    sorted_flds = sorted(flds.items(), key=lambda kv: kv[1].get("order", 0))
    output[wt] = [
        {
            "field_name": name,
            "display_name": info.get("display_name", ""),
            "data_type": info.get("data_type", ""),
            "order": info.get("order", 0),
            "required": info.get("required", False),
            "options": info.get("options", []),
        }
        for name, info in sorted_flds
    ]

json_path = "discovered_fields.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)
print(f"\nJSON saved to {json_path}")

print(f"\n{'='*80}")
print("Done")
