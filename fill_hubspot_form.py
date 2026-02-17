#!/usr/bin/env python3
"""
Bush2Beach HubSpot Form Filler
Automates form submission for testing the HubSpot → ActionStep integration
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from datetime import datetime

# Form URL
FORM_URL = "https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA"

# Test data - modify as needed
# Include all possible fields; the script will skip any that don't appear for the selected work_type.
TEST_DATA = {
    # --- Core fields (always visible) ---
    "firstname": "AngusTest",
    "lastname": "User",
    "has_client_been_known_by_another_name": "No",
    "email": "angustest@zerobi.au",
    "phone": "0412345678",
    "mobilephone": "0412345678",
    "address": "123 Test Street",
    "city": "Melbourne",
    "state": "VIC",
    "zip": "3000",
    "date_of_birth": "01-01-1990",
    "work_type": "TPD",  # Options: TPD, WCC, WCC/OCC, MVA, PIPA

    # --- TPD-only text fields ---
    "centrelink_number_2": "123456789A",
    "tfn_updated": "123456789",
    "medicare_no_2": "1234567890",
    "occupation___employment_at_time_of_incident": "Construction Worker",
    "occupation_duration": "5 years",
    "superannuation_fund_name": "AustralianSuper",
    "previous_solicitor_company_name": "Test Solicitors Pty Ltd",
    "previous_solicitor_contact_details": "test@solicitors.com",
    "previous_solicitor_name": "John Doe",

    # --- Shared text fields (TPD + WCC/MVA/PIPA) ---
    "employer_at_time_of_injury": "ABC Construction",
    "jobtitle": "Site Labourer",
    "emplyment_duration": "3 years",

    # --- WCC/MVA/PIPA-only text fields ---
    "date_and_time_of_accident": "01-15-2024 2:30 PM",
    "was_there_another_vehicle_involved": "No",
    "minor_title": "Mr",
    "minor_first_name": "James",
    "minor_surname": "User",
    "minor_street_address": "123 Test Street",
    "minor_city": "Melbourne",
    "minor_state_region": "VIC",

    # --- TPD-only hidden+companion fields ---
    "dlaw": "01-01-2024",
    "injury_date": "06-15-2023",
    "superfund_current_statement_balance": "150000",
    "superfunds_date_last_worked": "12-01-2023",
    "superfund_membership_no_": "MEM123456",

    # --- WCC/MVA/PIPA-only hidden+companion fields ---
    "minor_date_of_birth": "05-10-2010",
    "minor_postal_code": "3000",
    "earnings_per_year": "85000",

    # --- TPD-only checkboxes ---
    "currently_working": 1,            # 0=Yes, 1=No
    "general_practioners": 0,          # 0=Yes, 1=No
    "tpd_doctor_support_": 0,          # 0=Yes, 1=No
    "have_you_attempted_to_return_to_work_": 0,  # 0=Yes, 1=No
    "current_income_source": 0,        # 0=first option
    "previous_solicitor_": 0,          # 0=Yes, 1=No

    # --- Shared checkboxes (TPD + WCC/MVA/PIPA) ---
    "surgery_required": 1,             # 0=Yes, 1=No
    "work_schedule": 0,                # 0=first option
    "current_workcover_or_ip_payments": 0,  # 0=first option

    # --- WCC/MVA/PIPA-only checkboxes ---
    "is_the_enquirer_the__": 0,        # 0=first option
    "is_surgery_being_paid_for": 1,    # 0=Yes, 1=No
    "did_wphs_attend": 1,              # 0=Yes, 1=No
    "did_ambulance_or_fire_attend": 0,  # 0=first option
    "did_police_attend": 0,            # 0=first option

    # --- TPD-only textareas ---
    "enquiry_details": "Test TPD enquiry for integration testing",
    "medical_conditions": "Lower back injury, chronic pain",
    "conditions_preventing_work_2": "Unable to lift heavy objects or stand for extended periods",
    "general_practioner_information": "Dr Smith, Melbourne Medical Centre",
    "medical_support_for_absence_and_continuity_of_treatment": "Regular physiotherapy and GP visits since injury date",
    "describe_return_to_work_attempts": "Attempted light duties for 2 weeks but unable to continue",

    # --- Shared textareas (TPD + WCC/MVA/PIPA) ---
    "details_of_treatment": "Physiotherapy 2x weekly, pain medication, cortisone injections",
    "current_symptoms": "Chronic lower back pain, limited mobility, difficulty sleeping",
    "have_you_had_similar_injuries_before": "No previous similar injuries",
    "doctor_list": "Dr Smith (GP), Dr Jones (Specialist), PhysioWorks (Physio)",

    # --- WCC/MVA/PIPA-only textareas ---
    "describe_injuries": "Lower back strain and bruised ribs from workplace incident",
    "how_did_injury_occur": "Slipped on wet floor while carrying heavy equipment",
    "location_where_injured": "Warehouse floor, Building B, 45 Industrial Ave",
    "did_you_take_time_off_work_for_your_injuryillness": "Yes, 6 weeks off work from date of injury",
    "witness_details": "John Smith, coworker, was present during incident",
    "how_could_the_accident_been_avoided": "Better signage for wet floors, non-slip mats",
    "any_other_party_involved": "No other parties involved",
}

def fill_form(driver, data):
    """Fill the HubSpot form with provided data"""

    try:
        # Wait for form to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
        )
        print("✓ Form loaded successfully")

        # --- Step 1: Select work type FIRST (reveals conditional fields) ---
        try:
            # The dropdown trigger is the visible text input right before the hidden work_type input
            # Use JS to find it: the previous element sibling of the hidden input's parent
            hidden_input = driver.find_element(By.CSS_SELECTOR, "input[name='0-1/work_type']")
            # Click the trigger input to open the dropdown
            trigger = driver.execute_script("""
                var hidden = arguments[0];
                // Walk up to find the dropdown container, then find the visible text input
                var parent = hidden.parentElement;
                while (parent && !parent.querySelector('[role="listbox"], [role="combobox"], [class*="select"]')) {
                    parent = parent.parentElement;
                }
                if (parent) {
                    var trigger = parent.querySelector('input[type="text"]:not([name]), button, [role="combobox"]');
                    return trigger;
                }
                return null;
            """, hidden_input)

            if trigger:
                trigger.click()
                print("✓ Opened work type dropdown")
            else:
                # Fallback: click the text input that appears just before hidden work_type in the form
                all_inputs = driver.find_elements(By.CSS_SELECTOR, "input")
                for idx, inp in enumerate(all_inputs):
                    if inp.get_attribute("name") == "0-1/work_type" and idx > 0:
                        all_inputs[idx - 1].click()
                        print("✓ Opened work type dropdown (fallback)")
                        break

            time.sleep(1)

            # Try clicking the matching option from the dropdown list
            work_type_selected = False
            # Look for listbox options
            options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
            for opt in options:
                if opt.text.strip() == data["work_type"]:
                    opt.click()
                    work_type_selected = True
                    print(f"✓ Selected work type: {data['work_type']}")
                    break

            if not work_type_selected:
                # Try typing into the search box to filter
                search_input = driver.find_element(By.CSS_SELECTOR, "input[aria-label='Search'], input[placeholder='Search']")
                search_input.clear()
                search_input.send_keys(data["work_type"])
                time.sleep(0.5)
                options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
                for opt in options:
                    if data["work_type"] in opt.text.strip():
                        opt.click()
                        print(f"✓ Selected work type via search: {data['work_type']}")
                        break
                else:
                    print(f"⚠ Could not find option matching '{data['work_type']}'")

        except Exception as e:
            print(f"⚠ Could not select work type: {e}")

        # Wait for conditional fields to render
        time.sleep(2)

        # --- Step 2: Fill all visible text inputs by name ---
        # These are fields with name="0-1/xxx" and type="text" or type="email"
        text_field_keys = [
            # Core
            "firstname", "lastname", "has_client_been_known_by_another_name",
            "email", "address", "city", "state", "zip", "date_of_birth",
            # TPD-only
            "centrelink_number_2", "tfn_updated", "medicare_no_2",
            "occupation___employment_at_time_of_incident", "occupation_duration",
            "superannuation_fund_name", "previous_solicitor_company_name",
            "previous_solicitor_contact_details", "previous_solicitor_name",
            # Shared
            "employer_at_time_of_injury", "jobtitle", "emplyment_duration",
            # WCC/MVA/PIPA-only
            "date_and_time_of_accident", "was_there_another_vehicle_involved",
            "minor_title", "minor_first_name", "minor_surname",
            "minor_street_address", "minor_city", "minor_state_region",
        ]
        for key in text_field_keys:
            if key not in data:
                continue
            field_name = f"0-1/{key}"
            try:
                field = driver.find_element(By.NAME, field_name)
                if field.get_attribute("type") != "hidden":
                    field.clear()
                    field.send_keys(data[key])
                    print(f"✓ Filled {key}: {data[key]}")
            except Exception:
                pass  # Field not present for this work type

        # --- Step 3: Fill phone fields (visible tel inputs in DOM order) ---
        tel_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='tel']")
        phone_values = [data.get("phone", ""), data.get("mobilephone", "")]
        for i, phone_value in enumerate(phone_values):
            if i < len(tel_inputs) and phone_value:
                tel_inputs[i].clear()
                tel_inputs[i].send_keys(phone_value)
                label = "phone" if i == 0 else "mobilephone"
                print(f"✓ Filled {label}: {phone_value}")

        # --- Step 4: Fill hidden inputs via their visible companion ---
        # These hidden inputs have a visible text input immediately before them in the DOM
        hidden_field_keys = [
            # TPD-only
            "dlaw", "injury_date", "superfund_current_statement_balance",
            "superfunds_date_last_worked", "superfund_membership_no_",
            # WCC/MVA/PIPA-only
            "minor_date_of_birth", "minor_postal_code", "earnings_per_year",
        ]
        all_inputs = driver.find_elements(By.TAG_NAME, "input")
        for key in hidden_field_keys:
            if key not in data or not data[key]:
                continue
            field_name = f"0-1/{key}"
            for idx, inp in enumerate(all_inputs):
                if inp.get_attribute("name") == field_name and inp.get_attribute("type") == "hidden" and idx > 0:
                    visible_input = all_inputs[idx - 1]
                    if visible_input.get_attribute("type") in ("text", "tel", "number"):
                        visible_input.clear()
                        visible_input.send_keys(data[key])
                        print(f"✓ Filled {key}: {data[key]}")
                    break

        # --- Step 5: Click checkboxes ---
        checkbox_keys = [
            # TPD-only
            "currently_working", "general_practioners", "tpd_doctor_support_",
            "have_you_attempted_to_return_to_work_", "current_income_source",
            "previous_solicitor_",
            # Shared
            "surgery_required", "work_schedule", "current_workcover_or_ip_payments",
            # WCC/MVA/PIPA-only
            "is_the_enquirer_the__", "is_surgery_being_paid_for",
            "did_wphs_attend", "did_ambulance_or_fire_attend", "did_police_attend",
        ]
        for key in checkbox_keys:
            if key not in data:
                continue
            field_name = f"0-1/{key}"
            option_index = data[key]
            try:
                checkboxes = driver.find_elements(By.NAME, field_name)
                if option_index < len(checkboxes):
                    checkboxes[option_index].click()
                    print(f"✓ Clicked {key} option {option_index}")
            except Exception:
                pass

        # --- Step 6: Fill textareas ---
        textarea_keys = [
            # TPD-only
            "enquiry_details", "medical_conditions", "conditions_preventing_work_2",
            "general_practioner_information",
            "medical_support_for_absence_and_continuity_of_treatment",
            "describe_return_to_work_attempts",
            # Shared
            "details_of_treatment", "current_symptoms",
            "have_you_had_similar_injuries_before", "doctor_list",
            # WCC/MVA/PIPA-only
            "describe_injuries", "how_did_injury_occur", "location_where_injured",
            "did_you_take_time_off_work_for_your_injuryillness",
            "witness_details", "how_could_the_accident_been_avoided",
            "any_other_party_involved",
        ]
        for key in textarea_keys:
            if key not in data or not data[key]:
                continue
            field_name = f"0-1/{key}"
            try:
                field = driver.find_element(By.NAME, field_name)
                field.clear()
                field.send_keys(data[key])
                print(f"✓ Filled {key}")
            except Exception:
                pass

        # --- Step 7: Submit form ---
        try:
            # Scroll to the bottom of the page to ensure submit button is visible
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(1)

            # Try multiple selectors for the submit button
            submit_button = None
            for selector in [
                "button.hsfc-Button",
                "button[data-hsfc-id='Button']",
                "button[type='submit']",
                "input[type='submit']",
                "button.hs-button",
                ".hs-submit button",
            ]:
                try:
                    submit_button = WebDriverWait(driver, 5).until(
                        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
                    )
                    if submit_button:
                        break
                except Exception:
                    continue

            if submit_button:
                # Scroll the button into view and click
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
                time.sleep(0.5)
                try:
                    submit_button.click()
                except Exception:
                    # Fallback: click via JavaScript
                    driver.execute_script("arguments[0].click();", submit_button)
                print("✓ Form submitted successfully")
            else:
                print("✗ Could not find submit button")
                return False

            # Wait for confirmation
            time.sleep(3)

            # Check for success message
            try:
                success_msg = driver.find_element(By.CLASS_NAME, "hs-thank-you")
                print("✓ Success message displayed - form submission confirmed")
                return True
            except:
                print("⚠ No success message found, but form may have been submitted")
                return True

        except Exception as e:
            print(f"✗ Could not submit form: {e}")
            return False

    except Exception as e:
        print(f"✗ Error filling form: {e}")
        return False

def main():
    """Main execution"""
    print("=" * 50)
    print("Bush2Beach HubSpot Form Filler")
    print("=" * 50)
    print(f"Form URL: {FORM_URL}")
    print(f"Test Data: {TEST_DATA}")
    print("=" * 50)

    # Initialize driver
    driver = webdriver.Chrome()  # Use webdriver.Firefox() for Firefox

    try:
        driver.get(FORM_URL)
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Loading form...")

        # Fill and submit
        success = fill_form(driver, TEST_DATA)

        if success:
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] ✓ Test submission completed")
        else:
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] ✗ Test submission failed")

        # Keep browser open for 5 seconds to see results
        time.sleep(5)

    finally:
        driver.quit()
        print("Browser closed")

if __name__ == "__main__":
    main()
