# Bush2Beach — HubSpot → ActionStep Integration

## Final Delivery Document

| | |
|---|---|
| **Client** | Bush2Beach Legal |
| **Delivered By** | Native Schema |
| **Date** | 17 February 2026 |
| **Status** | Complete — Ready for Activation |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Solution Overview](#2-solution-overview)
3. [Workflow Architecture](#3-workflow-architecture)
4. [Complete Field Reference](#4-complete-field-reference)
5. [Work Type Routing](#5-work-type-routing)
6. [Test Results](#6-test-results)
7. [Testing Tools](#7-testing-tools)
8. [Troubleshooting](#8-troubleshooting)
9. [Go-Live Checklist](#9-go-live-checklist)

---

## 1. Executive Summary

We built an automated integration that captures enquiry submissions from a HubSpot form and creates corresponding **contacts** and **matters** in ActionStep, intelligently routing each submission to the appropriate work type.

**What was delivered:**

- A HubSpot form (`Enquiree_bush2beach`) capturing client intake data across five work types
- A Zapier automation (`Bush2BeachHubspotAS`) that creates contacts and matters in ActionStep
- Conditional logic routing submissions to TPD, WCC, WCC/OCC, MVA, or PIPA matter types
- Automated test scripts for ongoing validation
- Full documentation and field reference

**Key results:**

- 5/5 work types tested and verified — **100% success rate**
- Contacts created correctly in ActionStep
- Matters created with correct work type routing
- All custom fields mapped and populated

---

## 2. Solution Overview

### Connected Systems

| System | Role |
|--------|------|
| **HubSpot** | Client-facing enquiry form — captures lead data |
| **Zapier** | Automation middleware — routes data between systems |
| **ActionStep** | Practice management — stores contacts and creates matters |

### HubSpot Form

| Property | Value |
|----------|-------|
| Form Name | `Enquiree_bush2beach` |
| Form ID | `20c34a22-f051-43ba-a5c6-1e8f477b2630` |
| Form URL | https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA |

### Zap Details

| Property | Value |
|----------|-------|
| Zap Name | `Bush2BeachHubspotAS` |
| Trigger | HubSpot Form Submission (Webhook) |
| Steps | 13 (Trigger → Contact → 5 Parallel Paths × 2 steps each) |

---

## 3. Workflow Architecture

```
┌─────────────────────────────────┐
│   HubSpot Form Submission       │
│   (Enquiree_bush2beach)         │
└───────────────┬─────────────────┘
                │
                ▼
┌─────────────────────────────────┐
│   Step 2: Search/Create Contact │
│   in ActionStep                 │
│                                 │
│   Maps: Name, Email, Phone,    │
│   Address, DOB, Occupation      │
└───────────────┬─────────────────┘
                │
                ▼
┌─────────────────────────────────┐
│   Step 3: Route by Work Type    │
│   (Parallel Paths)              │
├─────┬─────┬─────┬─────┬────────┤
│     │     │     │     │        │
▼     ▼     ▼     ▼     ▼        │
TPD  WCC  WCC   MVA  PIPA       │
           OCC                    │
│     │     │     │     │        │
▼     ▼     ▼     ▼     ▼        │
┌─────────────────────────────────┐
│   Create Matter in ActionStep   │
│   with work-type-specific       │
│   custom fields                 │
└─────────────────────────────────┘
```

### Contact Creation (Step 2)

When a form is submitted, the Zap first searches ActionStep for an existing contact by email. If none exists, it creates one.

| HubSpot Field | ActionStep Field |
|---|---|
| First Name | First Name |
| Last Name | Last Name |
| Email | Email |
| Phone | SMS (Mobile) |
| Address | Physical Address Line 1 |
| City | Physical City |
| State | Physical State/Province |
| Postal Code | Physical Post Code |
| Country | AU (Australia) |
| Date of Birth | Birth Timestamp |
| Occupation | Occupation |
| HS Object ID | Import External Reference |

### Matter Creation (Steps 5–13)

Each matter is created with these standard fields:

| Field | Description |
|-------|-------------|
| Action Type | TPD, MVA, WCC, WCC OCC, or PIPA |
| Action Name | `{Last Name}, {First Name} - {Work Type}` |
| Action Status | Active |
| Participant ID — Client | Contact from Step 2 |
| Participant ID — Responsible Lawyer | Lead lawyer |
| Participant ID — Firm | Firm identifier |
| Participant ID — Person Assisting | Support person / paralegal |

---

## 4. Complete Field Reference

### 4.1 Common Fields — All Work Types (22 fields)

These fields appear on every form submission regardless of work type.

| # | Field Name | Input Type | Description |
|---|---|---|---|
| 1 | `firstname` | text | Client first name |
| 2 | `lastname` | text | Client last name |
| 3 | `has_client_been_known_by_another_name` | text | Previous / alternate name |
| 4 | `email` | email | Client email address |
| 5 | `phone` | tel | Phone number |
| 6 | `mobilephone` | tel | Mobile phone number |
| 7 | `address` | text | Street address |
| 8 | `city` | text | City / suburb |
| 9 | `state` | text | State (VIC, NSW, QLD, etc.) |
| 10 | `zip` | text | Postal code |
| 11 | `date_of_birth` | text | Date of birth (MM-DD-YYYY) |
| 12 | `work_type` | dropdown | TPD, WCC, WCC/OCC, MVA, or PIPA |
| 13 | `employer_at_time_of_injury` | text | Employer name at time of injury |
| 14 | `jobtitle` | text | Job title |
| 15 | `emplyment_duration` | text | Employment duration |
| 16 | `surgery_required` | checkbox (2) | Yes / No |
| 17 | `work_schedule` | checkbox (4) | Work schedule options |
| 18 | `current_workcover_or_ip_payments` | checkbox (3) | Current payment status |
| 19 | `details_of_treatment` | textarea | Treatment details |
| 20 | `current_symptoms` | textarea | Current symptoms description |
| 21 | `have_you_had_similar_injuries_before` | textarea | Prior injury history |
| 22 | `doctor_list` | textarea | List of treating doctors |

---

### 4.2 TPD-Only Fields (26 fields)

These fields appear only when **Work Type = TPD**.

| # | Field Name | Input Type | Description |
|---|---|---|---|
| 1 | `centrelink_number_2` | text | Centrelink reference number |
| 2 | `tfn_updated` | text | Tax File Number |
| 3 | `medicare_no_2` | text | Medicare number |
| 4 | `occupation___employment_at_time_of_incident` | text | Occupation at time of incident |
| 5 | `occupation_duration` | text | Duration in occupation |
| 6 | `superannuation_fund_name` | text | Super fund name |
| 7 | `previous_solicitor_company_name` | text | Previous solicitor firm |
| 8 | `previous_solicitor_contact_details` | text | Previous solicitor contact info |
| 9 | `previous_solicitor_name` | text | Previous solicitor name |
| 10 | `dlaw` | date (companion) | Date of last actual work |
| 11 | `injury_date` | date (companion) | Date of injury |
| 12 | `superfund_current_statement_balance` | number (companion) | Super fund balance |
| 13 | `superfunds_date_last_worked` | date (companion) | Super fund — date last worked |
| 14 | `superfund_membership_no_` | text (companion) | Super fund membership number |
| 15 | `currently_working` | checkbox (2) | Yes / No |
| 16 | `general_practioners` | checkbox (2) | Has GP — Yes / No |
| 17 | `tpd_doctor_support_` | checkbox (2) | Doctor supports TPD claim — Yes / No |
| 18 | `have_you_attempted_to_return_to_work_` | checkbox (2) | Attempted RTW — Yes / No |
| 19 | `current_income_source` | checkbox (4) | Current income source |
| 20 | `previous_solicitor_` | checkbox (2) | Has previous solicitor — Yes / No |
| 21 | `enquiry_details` | textarea | Enquiry details |
| 22 | `medical_conditions` | textarea | Medical conditions |
| 23 | `conditions_preventing_work_2` | textarea | Conditions preventing work |
| 24 | `general_practioner_information` | textarea | GP details |
| 25 | `medical_support_for_absence_and_continuity_of_treatment` | textarea | Medical support evidence |
| 26 | `describe_return_to_work_attempts` | textarea | RTW attempt description |

**TPD total: 22 common + 26 unique = 48 fields**

---

### 4.3 WCC / WCC-OCC / MVA / PIPA Fields (23 fields)

These fields appear when **Work Type = WCC, WCC/OCC, MVA, or PIPA**. All four types share an identical field set.

| # | Field Name | Input Type | Description |
|---|---|---|---|
| 1 | `date_and_time_of_accident` | text | Date and time of accident |
| 2 | `was_there_another_vehicle_involved` | text | Another vehicle involved |
| 3 | `minor_title` | text | Minor's title (Mr, Ms, etc.) |
| 4 | `minor_first_name` | text | Minor's first name |
| 5 | `minor_surname` | text | Minor's surname |
| 6 | `minor_street_address` | text | Minor's street address |
| 7 | `minor_city` | text | Minor's city |
| 8 | `minor_state_region` | text | Minor's state / region |
| 9 | `minor_date_of_birth` | date (companion) | Minor's date of birth |
| 10 | `minor_postal_code` | text (companion) | Minor's postal code |
| 11 | `earnings_per_year` | number (companion) | Annual earnings |
| 12 | `is_the_enquirer_the__` | checkbox (2) | Enquirer relationship |
| 13 | `is_surgery_being_paid_for` | checkbox (2) | Surgery being paid for — Yes / No |
| 14 | `did_wphs_attend` | checkbox (2) | WPHS attended — Yes / No |
| 15 | `did_ambulance_or_fire_attend` | checkbox (4) | Ambulance / fire attendance |
| 16 | `did_police_attend` | checkbox (3) | Police attendance |
| 17 | `describe_injuries` | textarea | Injury description |
| 18 | `how_did_injury_occur` | textarea | How injury occurred |
| 19 | `location_where_injured` | textarea | Location of injury |
| 20 | `did_you_take_time_off_work_for_your_injuryillness` | textarea | Time off work details |
| 21 | `witness_details` | textarea | Witness information |
| 22 | `how_could_the_accident_been_avoided` | textarea | Accident prevention details |
| 23 | `any_other_party_involved` | textarea | Other parties involved |

**WCC / WCC-OCC / MVA / PIPA total: 22 common + 23 unique = 45 fields each**

---

### 4.4 Field Summary

| Work Type | Common Fields | Unique Fields | Total |
|-----------|:---:|:---:|:---:|
| **TPD** | 22 | 26 | 48 |
| **WCC** | 22 | 23 | 45 |
| **WCC/OCC** | 22 | 23 | 45 |
| **MVA** | 22 | 23 | 45 |
| **PIPA** | 22 | 23 | 45 |

---

## 5. Work Type Routing

The Zap uses parallel paths to route each submission to the correct matter type. The routing is based on the `work_type` dropdown value from the form.

| Work Type | Description | Zap Path |
|-----------|-------------|----------|
| **TPD** | Total and Permanent Disability | Path A → Step 5 |
| **WCC** | Workers Compensation Claim | Path B → Step 7 |
| **WCC/OCC** | Workers Comp — Occupational Disease | Path C → Step 9 |
| **MVA** | Motor Vehicle Accident | Path D → Step 11 |
| **PIPA** | Personal Injury Protection Act | Path E → Step 13 |

### Conditional Form Behaviour

The HubSpot form uses conditional visibility:

- Selecting **TPD** reveals 26 TPD-specific fields (super fund details, RTW attempts, income source, etc.)
- Selecting **WCC, WCC/OCC, MVA, or PIPA** reveals 23 shared claim fields (accident details, minor details, witness info, etc.)
- The 22 common fields are always visible regardless of work type

---

## 6. Test Results

### Test Submissions — 17 February 2026

| # | Work Type | Name | City | State | Result |
|---|-----------|------|------|-------|--------|
| 1 | TPD | Liam Henderson | Melbourne | VIC | ✓ Success |
| 2 | WCC | Emily Nguyen | Brisbane | QLD | ✓ Success |
| 3 | MVA | James O'Brien | Sydney | NSW | ✓ Success |
| 4 | WCC/OCC | Sophie Patel | South Brisbane | QLD | ✓ Success |
| 5 | PIPA | Marcus Webb | Perth | WA | ✓ Success |

**Success Rate: 100% (5/5)**

### Verified in ActionStep

- ✓ All 5 contacts created with correct details
- ✓ All 5 matters created under correct work types
- ✓ Custom fields populated for each work type
- ✓ No duplicate contacts generated

*Screenshots of ActionStep matters and contacts are included in the test folder.*

---

## 7. Testing Tools

Three scripts are provided for ongoing testing and validation.

| Script | Language | Purpose |
|--------|----------|---------|
| `fill_hubspot_form.py` | Python | Single form submission — quick spot checks |
| `fill_hubspot_form_batch.py` | Python | Batch submission (all 5 work types) — full regression |
| `fill_hubspot_form.js` | Node.js | Single form submission — JavaScript alternative |

### Requirements

- Python 3.7+ with `selenium` package (managed via `uv`)
- Chrome browser with ChromeDriver
- Node.js 12+ with `puppeteer` (for JS script only)

### Running Tests

```bash
# Single submission (defaults to TPD)
uv run python fill_hubspot_form.py

# Batch submission (all 5 work types)
uv run python fill_hubspot_form_batch.py
```

### Customising Test Data

Edit the `TEST_DATA` dictionary in `fill_hubspot_form.py` to change field values:

```python
TEST_DATA = {
    "firstname": "Jane",
    "lastname": "Smith",
    "email": "jane.smith@example.com",
    "work_type": "WCC",  # TPD, WCC, WCC/OCC, MVA, PIPA
    # ... remaining fields
}
```

The batch script (`fill_hubspot_form_batch.py`) randomises email addresses automatically to prevent duplicate submissions.

---

## 8. Troubleshooting

### Integration Issues

| Issue | Check | Resolution |
|-------|-------|------------|
| Contact not created in ActionStep | Is the email valid and unique? | Verify HubSpot email field mapping |
| Matter created with wrong work type | Does the form `work_type` value match? | Confirm dropdown values match ActionStep exactly |
| Custom fields not populating | Are field names spelled correctly? | Cross-reference field names between HubSpot and ActionStep |
| Zap runs but no matter created | Do the assigned lawyer/firm IDs exist? | Ensure Participant IDs are valid |
| Duplicate contacts | Is the search step matching correctly? | Check search criteria (email match) |

### Script Issues

| Issue | Resolution |
|-------|------------|
| "Chrome driver not found" | Download ChromeDriver matching your Chrome version |
| "Field not found" warnings | Field may not be visible for the selected work type — this is expected behaviour |
| "Form submitted but no success message" | Normal — verify in ActionStep directly |
| Form not loading | Check URL is accessible; increase wait time in script |

### Verifying a Zap Run

1. **Zapier** → Zaps → `Bush2BeachHubspotAS` → View Zap Runs
2. Confirm each step executed without errors
3. **ActionStep** → Matters → Search for the submitted name
4. Verify contact details match the form submission
5. Verify matter work type and custom fields are correct

---

## 9. Go-Live Checklist

### Pre-Activation

- [x] HubSpot form tested with all 5 work types
- [x] Contacts created correctly in ActionStep
- [x] Matters created with correct work type routing
- [x] Custom fields mapped and populated
- [x] No duplicate contacts generated
- [x] Automated test scripts validated (100% pass rate)
- [x] Documentation complete

### Activation Steps

- [ ] Review Participant IDs (Responsible Lawyer, Firm, Person Assisting) — confirm they point to production users
- [ ] Activate the Zap in Zapier
- [ ] Submit one live test per work type to confirm end-to-end flow
- [ ] Verify matters appear correctly in ActionStep
- [ ] Brief the team on the new intake workflow
- [ ] Set up Zapier error notifications (email alerts on failure)

### Post-Activation Monitoring

- [ ] Monitor first 10 live submissions for correct routing
- [ ] Review ActionStep matters weekly for the first month
- [ ] Confirm no field mapping drift after HubSpot form updates
- [ ] Document any manual adjustments needed

---

## Deliverables Summary

| Item | Location |
|------|----------|
| Zap Configuration | Zapier — `Bush2BeachHubspotAS` |
| HubSpot Form | `Enquiree_bush2beach` (Form ID: `20c34a22-f051-43ba-a5c6-1e8f477b2630`) |
| Test Report | `test/Bush2Beach_Test_Report.md` |
| Field Discovery Output | `test/fields.txt` |
| Single Submission Script | `fill_hubspot_form.py` |
| Batch Submission Script | `fill_hubspot_form_batch.py` |
| Field Discovery Script | `discover_fields.py` |
| Setup Guide | `FORM_FILLER_SETUP_GUIDE.md` |
| This Document | `Bush2Beach_Final_Delivery.md` |

---

*Prepared by Native Schema — 17 February 2026*
