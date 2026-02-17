#!/usr/bin/env python3
"""Discover all form fields for each work type and show distinct fields."""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

FORM_URL = "https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA"
WORK_TYPES = ["TPD", "WCC", "WCC/OCC", "MVA", "PIPA"]


def collect_fields(driver):
    """Collect all named form fields, returning a list of (name, type, tag, option_count) tuples.
    For checkboxes, groups them by name with count of options."""
    fields = {}  # name -> {type, tag, option_count, placeholder}
    for tag in ("input", "select", "textarea"):
        for el in driver.find_elements(By.TAG_NAME, tag):
            name = el.get_attribute("name") or ""
            if not name or name == "hs_context":
                continue
            type_ = el.get_attribute("type") or tag
            placeholder = el.get_attribute("placeholder") or ""
            key = name
            if key in fields:
                # Increment option count for checkboxes
                if type_ == "checkbox":
                    fields[key]["option_count"] += 1
            else:
                fields[key] = {
                    "type": type_,
                    "tag": tag,
                    "option_count": 1,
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


# ── Main ──────────────────────────────────────────────────────────────────────
all_type_fields = {}  # work_type -> {field_name: info}

driver = webdriver.Chrome()
try:
    for wt in WORK_TYPES:
        print(f"\n▶ Discovering fields for: {wt}")
        if select_work_type(driver, wt):
            all_type_fields[wt] = collect_fields(driver)
            print(f"  Found {len(all_type_fields[wt])} fields")
        else:
            all_type_fields[wt] = {}
finally:
    driver.quit()

# ── Compute common vs distinct fields ────────────────────────────────────────
all_field_names = set()
for fields in all_type_fields.values():
    all_field_names.update(fields.keys())

# Fields common to ALL work types
common_fields = set(all_field_names)
for fields in all_type_fields.values():
    common_fields &= set(fields.keys())

# ── Output ───────────────────────────────────────────────────────────────────
print(f"\n{'='*80}")
print(f"COMMON FIELDS (present in ALL {len(WORK_TYPES)} work types)")
print(f"{'='*80}")
# Use first work type's info for display
ref = all_type_fields[WORK_TYPES[0]]
for name in sorted(common_fields):
    info = ref.get(name, {})
    t = info.get("type", "?")
    opts = info.get("option_count", 1)
    suffix = f" ({opts} options)" if t == "checkbox" and opts > 1 else ""
    print(f"  {name:50s} type={t}{suffix}")

for wt in WORK_TYPES:
    unique = set(all_type_fields[wt].keys()) - common_fields
    print(f"\n{'='*80}")
    print(f"DISTINCT FIELDS ONLY IN: {wt}  ({len(unique)} fields)")
    print(f"{'='*80}")
    for name in sorted(unique):
        info = all_type_fields[wt][name]
        t = info["type"]
        opts = info["option_count"]
        ph = info["placeholder"]
        suffix = f" ({opts} options)" if t == "checkbox" and opts > 1 else ""
        ph_str = f" placeholder={ph!r}" if ph else ""
        print(f"  {name:50s} type={t}{suffix}{ph_str}")

# ── Also show which work types have each field ──────────────────────────────
print(f"\n{'='*80}")
print(f"FIELD PRESENCE MATRIX")
print(f"{'='*80}")
header = f"{'Field':50s} | " + " | ".join(f"{wt:8s}" for wt in WORK_TYPES)
print(header)
print("-" * len(header))
for name in sorted(all_field_names):
    if name in common_fields:
        continue  # Skip common, already shown
    row = f"{name:50s} | "
    for wt in WORK_TYPES:
        present = "✓" if name in all_type_fields[wt] else " "
        row += f"{present:^8s} | "
    print(row)

print(f"\n{'='*80}")
print("Done")
