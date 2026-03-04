# Bush2Beach HubSpot → ActionStep Workflow Test Report

| | |
|---|---|
| **Date** | 17 February 2026 |
| **Prepared By** | Native Schema |
| **Client** | Bush2Beach Legal |
| **Project** | HubSpot → ActionStep Integration |
| **Form URL** | https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA |
| **Status** | ✓ All Tests Passed |

---

## 1. Test Overview

Five test submissions were made to the HubSpot form, one for each work type, to verify the end-to-end workflow from HubSpot form submission through to ActionStep matter/contact creation.

## 2. Batch Submission Results

| # | Work Type | Name | Result | Time |
|---|-----------|------|--------|------|
| 1 | TPD | Liam Henderson | ✓ Success | 13:13:57 |
| 2 | WCC | Emily Nguyen | ✓ Success | 13:14:13 |
| 3 | MVA | James O'Brien | ✓ Success | 13:14:28 |
| 4 | WCC/OCC | Sophie Patel | ✓ Success | 13:14:44 |
| 5 | PIPA | Marcus Webb | ✓ Success | 13:14:59 |

**Success Rate: 100% (5/5)**

### Raw Output

```
============================================================
Bush2Beach HubSpot Batch Form Filler
============================================================
Form URL: https://7b8ck6.share-ap1.hsforms.com/2IMNKIvBRQ7qlxh6PR3smMA
Submissions to process: 5
============================================================

[13:13:57] Submission 1/5
  Work Type: TPD
  Name: Liam Henderson
  ✓ Submitted successfully
  Waiting 2.3s before next submission...

[13:14:13] Submission 2/5
  Work Type: WCC
  Name: Emily Nguyen
  ✓ Submitted successfully
  Waiting 2.2s before next submission...

[13:14:28] Submission 3/5
  Work Type: MVA
  Name: James O'Brien
  ✓ Submitted successfully
  Waiting 2.7s before next submission...

[13:14:44] Submission 4/5
  Work Type: WCC/OCC
  Name: Sophie Patel
  ✓ Submitted successfully
  Waiting 2.0s before next submission...

[13:14:59] Submission 5/5
  Work Type: PIPA
  Name: Marcus Webb
  ✓ Submitted successfully

============================================================
BATCH RESULTS
============================================================
Total Submissions: 5
✓ Successful: 5
✗ Failed: 0
Success Rate: 100.0%
============================================================
```

## 3. ActionStep Verification

### 3.1 Matters Created

![Test Matter Screenshot](Test%20Matter%20-%20Screenshot%202026-02-17%20131840.png)

### 3.2 Contacts Created

![Test Contacts Screenshot](Test%20Contacts%20-%20Screenshot%202026-02-17%20131925.png)

## 4. Fields Submitted Per Work Type

### Common Fields (all work types)
- First Name, Last Name, Known by Another Name
- Email, Phone, Mobile Phone
- Address, City, State, Postcode
- Date of Birth
- Work Type

### TPD-Specific Fields
- Centrelink Number, TFN, Medicare Number
- Occupation at Time of Incident, Occupation Duration
- Superannuation Fund Name, Membership No., Statement Balance
- Date Last Worked, Injury Date, DLAW
- Currently Working, General Practitioners, TPD Doctor Support
- Have You Attempted to Return to Work, Current Income Source
- Previous Solicitor details
- Enquiry Details, Medical Conditions, Conditions Preventing Work
- Medical Support for Absence, Describe Return to Work Attempts

### WCC / WCC-OCC / MVA / PIPA-Specific Fields
- Date and Time of Accident
- Was There Another Vehicle Involved
- Minor Details (Title, First Name, Surname, DOB, Address, City, State, Postcode)
- Earnings Per Year
- Is the Enquirer the..., Is Surgery Being Paid For
- Did WPHS Attend, Did Ambulance/Fire Attend, Did Police Attend
- Describe Injuries, How Did Injury Occur, Location Where Injured
- Time Off Work, Witness Details
- How Could the Accident Been Avoided, Any Other Party Involved

### Shared Fields (all work types)
- Employer at Time of Injury, Job Title, Employment Duration
- Surgery Required, Work Schedule, Current WorkCover/IP Payments
- Details of Treatment, Current Symptoms
- Have You Had Similar Injuries Before, Doctor List

## 5. Conclusion

All five work type submissions completed successfully with a 100% success rate. Matters and contacts were created in ActionStep as confirmed by the screenshots above.
