# Bush2Beach HubSpot to ActionStep Zap Documentation

## Overview

This Zap automates the capture of leads from a HubSpot form and creates corresponding matters in ActionStep, intelligently routing each submission to the appropriate work type (TPD, WCC, WCC OCC, MVA, or PIPA).

**Zap Name:** Bush2BeachHubspotAS  
**Status:** Draft (Ready for activation)  
**Connected Apps:** HubSpot, ActionStep``

---

## Workflow Structure

```
HubSpot Form Submission
         ↓
    [Step 1: Trigger]
    Form: Enquiree_bush2beach
         ↓
    [Step 2: Search/Create Contact]
    Search or create contact in ActionStep
         ↓
    [Step 3: Parallel Paths by Work Type]
    ├─ Path A: TPD → [Step 5: Create Matter - TPD]
    ├─ Path B: WCC → [Step 7: Create Matter - WCC]
    ├─ Path C: WCC OCC → [Step 9: Create Matter - WCC OCC]
    ├─ Path D: MVA → [Step 11: Create Matter - MVA]
    └─ Path E: PIPA → [Step 13: Create Matter - PIPA]
```

---

## Step-by-Step Breakdown

### Step 1: HubSpot Form Submission (Trigger)

| Property | Value |
|----------|-------|
| **App** | HubSpot |
| **Action** | Form Submission (Webhook) |
| **Form Name** | Enquiree_bush2beach |
| **Form ID** | 20c34a22-f051-43ba-a5c6-1e8f477b2630 |
| **Authentication** | Connected |

#### Data Captured from Form

- First Name, Last Name
- Email, Phone
- Address, City, State, Postal Code
- Date of Birth
- Employment/Occupation details
- **Work Type** (TPD, WCC, WCC OCC, MVA, PIPA)
- Enquiry details and custom fields

---

### Step 2: Search or Create Contact in ActionStep

| Property | Value |
|----------|-------|
| **App** | ActionStep |
| **Action** | Search or Create Contact |
| **Authentication** | Connected |

#### Field Mapping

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

**Purpose:** Ensures the contact exists in ActionStep before creating a matter. If the contact already exists, it's reused.

---

### Step 3: Parallel Paths by Work Type

Routes the submission to the correct Create Matter step based on the Work Type field from the HubSpot form.

The work type field determines which of the five paths (TPD, MVA, WCC, WCC OCC, or PIPA) processes the matter creation. Each path contains work-type-specific custom fields relevant to the claim category.

---

## Required Fields by Work Type

### Universal Required Fields (All Work Types)

| Field | Type | Description |
|-------|------|-------------|
| Action Type | Dropdown | TPD, MVA, WCC, WCC OCC, or PIPA |
| Action Name | Text | Unique matter name (e.g., "Williams, Angus - TPD") |
| Action Status | Dropdown | Active (standard for new matters) |
| Participant ID - Client | Integer | The contact created in Step 2 |
| Participant ID - Responsible Lawyer | Integer | Lead lawyer assigned to the matter |
| Participant ID - Firm | Integer | Firm identifier |
| Participant ID - Person Assisting | Integer | Support person/paralegal |

### Optional but Recommended Fields

| Field | Type | Use Case |
|-------|------|----------|
| File Reference | Text | Cross-reference between ActionStep and external systems |
| Import External Reference | Text | HubSpot Object ID for tracking |
| File Note | Text | Internal notes about the matter source |
| Priority | Integer | Matter urgency (1-5) |

---

## Work Type-Specific Custom Fields

### TPD (Total and Permanent Disability)

- Injury Date (DOA)
- Conditions Preventing Work
- General Practitioners
- Medical Support for absence
- Attempted to return to work
- Superannuation Fund Name/Member Number
- WorkCover Claims history
- Previous Solicitor details

### MVA (Motor Vehicle Accident)

- Employer at time of injury
- How injury occurred
- Location where injured
- Did Police attend / Incident Report
- Did Ambulance attend
- Similar injuries before (Y/N)
- Treatment details
- Current income/earnings

### WCC (Workers Compensation Claim)

- Employer at time of injury
- Employment Duration
- Injury details
- Time off work (Y/N)
- Doctor list
- Current symptoms
- Income source

### WCC OCC (Workers Comp - Occupational)

- Same as WCC with emphasis on occupational disease classification
- Additional occupational exposure history fields

### PIPA (Personal Injury Protection Act)

- Party involved details
- Incident location
- Medical treatment details
- Insurance information

## Troubleshooting Guide

### Issue: Contact not created in ActionStep
- **Check:** Is the email address valid and unique?
- **Action:** Verify HubSpot email field is mapped correctly

### Issue: Matter created but work type is incorrect
- **Check:** Does HubSpot form capture work type correctly?
- **Action:** Confirm the Work Type dropdown values match ActionStep exactly

### Issue: Custom fields not populating
- **Check:** Are the field names spelled correctly in ActionStep?
- **Action:** Cross-reference custom field names between HubSpot and ActionStep

### Issue: Zap runs but no matter is created
- **Check:** Does the assigned lawyer/firm exist in ActionStep?
- **Action:** Ensure Participant IDs are valid before testing

---
