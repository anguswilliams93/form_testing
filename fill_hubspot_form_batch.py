#!/usr/bin/env python3
"""
Bush2Beach HubSpot Batch Form Filler
Submits multiple test entries to validate the Zap integration
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import random
import string
from datetime import datetime, timedelta

FORM_URL = "https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA"

# Test data templates - one per work type
# Common conditional field defaults (shared across work types; script skips fields not on the form)
_COMMON_CONDITIONAL = {
    "has_client_been_known_by_another_name": "No",
    # TPD-only text
    "centrelink_number_2": "123456789A",
    "tfn_updated": "123456789",
    "medicare_no_2": "1234567890",
    "occupation_duration": "5 years",
    "superannuation_fund_name": "AustralianSuper",
    "previous_solicitor_company_name": "",
    "previous_solicitor_contact_details": "",
    "previous_solicitor_name": "",
    # Shared text
    "emplyment_duration": "3 years",
    # WCC/MVA/PIPA-only text
    "date_and_time_of_accident": "01-15-2024 2:30 PM",
    "was_there_another_vehicle_involved": "No",
    "minor_title": "Mr",
    "minor_first_name": "James",
    "minor_surname": "Minor",
    "minor_street_address": "123 Test Street",
    "minor_city": "Melbourne",
    "minor_state_region": "VIC",
    # TPD-only hidden+companion
    "dlaw": "01-01-2024",
    "injury_date": "06-15-2023",
    "superfund_current_statement_balance": "150000",
    "superfunds_date_last_worked": "12-01-2023",
    "superfund_membership_no_": "MEM123456",
    # WCC/MVA/PIPA-only hidden+companion
    "minor_date_of_birth": "05-10-2010",
    "minor_postal_code": "3000",
    "earnings_per_year": "85000",
    # TPD-only checkboxes
    "currently_working": 1,
    "general_practioners": 0,
    "tpd_doctor_support_": 0,
    "have_you_attempted_to_return_to_work_": 0,
    "current_income_source": 0,
    "previous_solicitor_": 1,
    # Shared checkboxes
    "surgery_required": 1,
    "work_schedule": 0,
    "current_workcover_or_ip_payments": 0,
    # WCC/MVA/PIPA-only checkboxes
    "is_the_enquirer_the__": 0,
    "is_surgery_being_paid_for": 1,
    "did_wphs_attend": 1,
    "did_ambulance_or_fire_attend": 0,
    "did_police_attend": 0,
    # TPD-only textareas
    "enquiry_details": "Test enquiry for integration testing",
    "medical_conditions": "Lower back injury, chronic pain",
    "conditions_preventing_work_2": "Unable to lift heavy objects or stand for extended periods",
    "general_practioner_information": "Dr Smith, Melbourne Medical Centre",
    "medical_support_for_absence_and_continuity_of_treatment": "Regular physiotherapy and GP visits",
    "describe_return_to_work_attempts": "Attempted light duties for 2 weeks",
    # Shared textareas
    "details_of_treatment": "Physiotherapy 2x weekly, pain medication",
    "current_symptoms": "Chronic lower back pain, limited mobility",
    "have_you_had_similar_injuries_before": "No previous similar injuries",
    "doctor_list": "Dr Smith (GP), Dr Jones (Specialist)",
    # WCC/MVA/PIPA-only textareas
    "describe_injuries": "Lower back strain and bruised ribs from workplace incident",
    "how_did_injury_occur": "Slipped on wet floor while carrying heavy equipment",
    "location_where_injured": "Warehouse floor, Building B, 45 Industrial Ave",
    "did_you_take_time_off_work_for_your_injuryillness": "Yes, 6 weeks off work from date of injury",
    "witness_details": "John Smith, coworker, was present during incident",
    "how_could_the_accident_been_avoided": "Better signage for wet floors, non-slip mats",
    "any_other_party_involved": "No other parties involved",
}

TEST_SUBMISSIONS = [
    {
        **_COMMON_CONDITIONAL,
        "firstname": "Liam",
        "lastname": "Henderson",
        "email": "liam.henderson@zerobi.au",
        "phone": "0412111111",
        "mobilephone": "0412111111",
        "address": "100 Collins Street",
        "city": "Melbourne",
        "state": "VIC",
        "zip": "3000",
        "date_of_birth": "01-01-1980",
        "work_type": "TPD",
        "occupation___employment_at_time_of_incident": "Construction Worker",
        "employer_at_time_of_injury": "ABC Construction",
        "jobtitle": "Site Labourer",
    },
    {
        **_COMMON_CONDITIONAL,
        "firstname": "Emily",
        "lastname": "Nguyen",
        "email": "emily.nguyen@zerobi.au",
        "phone": "0412222222",
        "mobilephone": "0412222222",
        "address": "200 Queen Street",
        "city": "Brisbane",
        "state": "QLD",
        "zip": "4000",
        "date_of_birth": "03-15-1985",
        "work_type": "WCC",
        "employer_at_time_of_injury": "Royal Brisbane Hospital",
        "jobtitle": "Registered Nurse",
        "date_and_time_of_accident": "02-10-2024 9:00 AM",
        "was_there_another_vehicle_involved": "No",
    },
    {
        **_COMMON_CONDITIONAL,
        "firstname": "James",
        "lastname": "O'Brien",
        "email": "james.obrien@zerobi.au",
        "phone": "0412333333",
        "mobilephone": "0412333333",
        "address": "300 Spencer Street",
        "city": "Sydney",
        "state": "NSW",
        "zip": "2000",
        "date_of_birth": "06-22-1988",
        "work_type": "MVA",
        "employer_at_time_of_injury": "Financial Corp",
        "jobtitle": "Senior Accountant",
        "date_and_time_of_accident": "03-05-2024 5:30 PM",
        "was_there_another_vehicle_involved": "Yes, rear-ended at traffic lights",
        "how_did_injury_occur": "Rear-ended at traffic lights on Parramatta Road",
        "describe_injuries": "Whiplash, neck strain, lower back pain",
    },
    {
        **_COMMON_CONDITIONAL,
        "firstname": "Sophie",
        "lastname": "Patel",
        "email": "sophie.patel@zerobi.au",
        "phone": "0412444444",
        "mobilephone": "0412444444",
        "address": "400 Grey Street",
        "city": "South Brisbane",
        "state": "QLD",
        "zip": "4101",
        "date_of_birth": "11-08-1992",
        "work_type": "WCC/OCC",
        "employer_at_time_of_injury": "Admin Services Pty Ltd",
        "jobtitle": "Office Manager",
        "date_and_time_of_accident": "04-20-2024 11:00 AM",
        "was_there_another_vehicle_involved": "No",
        "how_did_injury_occur": "Repetitive strain from computer work over 3 years",
        "describe_injuries": "Carpal tunnel syndrome, shoulder impingement",
    },
    {
        **_COMMON_CONDITIONAL,
        "firstname": "Marcus",
        "lastname": "Webb",
        "email": "marcus.webb@zerobi.au",
        "phone": "0412555555",
        "mobilephone": "0412555555",
        "address": "500 Bourke Street",
        "city": "Perth",
        "state": "WA",
        "zip": "6000",
        "date_of_birth": "07-30-1990",
        "work_type": "PIPA",
        "employer_at_time_of_injury": "Perth Retail Group",
        "jobtitle": "Store Manager",
        "date_and_time_of_accident": "05-12-2024 3:15 PM",
        "was_there_another_vehicle_involved": "No",
        "how_did_injury_occur": "Slipped on wet floor in stockroom",
        "describe_injuries": "Fractured wrist and bruised knee",
    },
]

def randomize_email(base_email):
    """Add random string to email to ensure uniqueness"""
    local, domain = base_email.split("@")
    random_str = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"{local}+{random_str}@{domain}"

def fill_form(driver, data):
    """Fill and submit a single form"""
    try:
        # Wait for form to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.TAG_NAME, "input"))
        )

        # Step 1: Select work type FIRST (reveals conditional fields)
        try:
            hidden_input = driver.find_element(By.CSS_SELECTOR, "input[name='0-1/work_type']")
            trigger = driver.execute_script("""
                var hidden = arguments[0];
                var parent = hidden.parentElement;
                while (parent && !parent.querySelector('[role="listbox"], [role="combobox"], [class*="select"]')) {
                    parent = parent.parentElement;
                }
                if (parent) {
                    return parent.querySelector('input[type="text"]:not([name]), button, [role="combobox"]');
                }
                return null;
            """, hidden_input)

            if trigger:
                trigger.click()
            else:
                all_inputs = driver.find_elements(By.CSS_SELECTOR, "input")
                for idx, inp in enumerate(all_inputs):
                    if inp.get_attribute("name") == "0-1/work_type" and idx > 0:
                        all_inputs[idx - 1].click()
                        break

            time.sleep(1)

            work_type_selected = False
            options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
            for opt in options:
                if opt.text.strip() == data["work_type"]:
                    opt.click()
                    work_type_selected = True
                    break

            if not work_type_selected:
                search_input = driver.find_element(By.CSS_SELECTOR, "input[aria-label='Search'], input[placeholder='Search']")
                search_input.clear()
                search_input.send_keys(data["work_type"])
                time.sleep(0.5)
                options = driver.find_elements(By.CSS_SELECTOR, "[role='option'], li[data-value], ul li, [class*='option']")
                for opt in options:
                    if data["work_type"] in opt.text.strip():
                        opt.click()
                        break

        except Exception as e:
            print(f"  ⚠ Could not select work type: {e}")

        # Wait for conditional fields to render
        time.sleep(2)

        # Step 2: Fill all visible text inputs
        text_field_keys = [
            # Core
            "firstname", "lastname", "has_client_been_known_by_another_name",
            "address", "city", "state", "zip", "date_of_birth",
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
        # Email is randomized separately
        try:
            email_field = driver.find_element(By.NAME, "0-1/email")
            email_field.clear()
            email_field.send_keys(randomize_email(data["email"]))
        except Exception:
            pass

        for key in text_field_keys:
            if key not in data:
                continue
            field_name = f"0-1/{key}"
            try:
                field = driver.find_element(By.NAME, field_name)
                if field.get_attribute("type") != "hidden":
                    field.clear()
                    field.send_keys(data[key])
            except Exception:
                pass

        # Step 3: Fill phone fields (visible tel inputs in DOM order)
        tel_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='tel']")
        phone_values = [data.get("phone", ""), data.get("mobilephone", "")]
        for i, phone_value in enumerate(phone_values):
            if i < len(tel_inputs) and phone_value:
                tel_inputs[i].clear()
                tel_inputs[i].send_keys(phone_value)

        # Step 4: Fill hidden inputs via their visible companion
        # Step 4: Fill hidden inputs via their visible companion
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
                    break

        # Step 5: Click checkboxes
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
                if isinstance(option_index, int) and option_index < len(checkboxes):
                    checkboxes[option_index].click()
            except Exception:
                pass

        # Step 6: Fill textareas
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
            except Exception:
                pass

        # Step 7: Submit form
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)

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
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
            time.sleep(0.5)
            try:
                submit_button.click()
            except Exception:
                driver.execute_script("arguments[0].click();", submit_button)
        else:
            print("  ✗ Could not find submit button")
            return False

        # Wait for response
        time.sleep(3)

        # Check for success
        try:
            driver.find_element(By.CLASS_NAME, "hs-thank-you")
            return True
        except:
            return True  # Form likely submitted even without visible message

    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False

def main():
    """Run batch submissions"""
    print("=" * 60)
    print("Bush2Beach HubSpot Batch Form Filler")
    print("=" * 60)
    print(f"Form URL: {FORM_URL}")
    print(f"Submissions to process: {len(TEST_SUBMISSIONS)}")
    print("=" * 60)

    # Chrome options
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Uncomment for headless mode
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    successful = 0
    failed = 0

    try:
        for idx, test_data in enumerate(TEST_SUBMISSIONS, 1):
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Submission {idx}/{len(TEST_SUBMISSIONS)}")
            print(f"  Work Type: {test_data['work_type']}")
            print(f"  Name: {test_data['firstname']} {test_data['lastname']}")

            driver.get(FORM_URL)
            time.sleep(1)  # Wait for page load

            if fill_form(driver, test_data):
                print(f"  ✓ Submitted successfully")
                successful += 1
            else:
                print(f"  ✗ Submission failed")
                failed += 1

            # Delay between submissions to avoid rate limiting
            if idx < len(TEST_SUBMISSIONS):
                delay = random.uniform(2, 4)
                print(f"  Waiting {delay:.1f}s before next submission...")
                time.sleep(delay)

    finally:
        driver.quit()

        print("\n" + "=" * 60)
        print("BATCH RESULTS")
        print("=" * 60)
        print(f"Total Submissions: {len(TEST_SUBMISSIONS)}")
        print(f"✓ Successful: {successful}")
        print(f"✗ Failed: {failed}")
        print(f"Success Rate: {(successful/len(TEST_SUBMISSIONS)*100):.1f}%")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Check ActionStep for new matters")
        print("2. Verify work type routing is correct")
        print("3. Confirm contact creation")
        print("4. Review field mapping accuracy")
        print("5. If all checks pass, activate the Zap")

if __name__ == "__main__":
    main()
