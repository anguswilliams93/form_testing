# HubSpot Form Filler Scripts - Setup & Usage Guide

## Overview

Three scripts available for different testing scenarios:

| Script | Purpose | Best For |
|--------|---------|----------|
| `fill_hubspot_form.py` | Single form submission | Quick manual testing |
| `fill_hubspot_form.js` | Single form submission (Node.js) | JavaScript preference |
| `fill_hubspot_form_batch.py` | Multiple submissions (one per work type) | Comprehensive Zap testing |

---

## Setup Instructions

### Option 1: Python (Recommended)

#### Requirements
- Python 3.7+
- Chrome/Chromium browser

#### Installation

```bash
# Install Selenium
pip install selenium

# Download ChromeDriver (must match your Chrome version)
# https://chromedriver.chromium.org/

# Verify installation
python3 --version
```

#### Quick Start (Single Submission)

```bash
python3 fill_hubspot_form.py
```

#### Batch Testing (Multiple Work Types)

```bash
python3 fill_hubspot_form_batch.py
```

---

### Option 2: Node.js

#### Requirements
- Node.js 12+
- npm

#### Installation

```bash
# Install Puppeteer
npm install puppeteer

# Or use yarn
yarn add puppeteer
```

#### Quick Start

```bash
node fill_hubspot_form.js
```

---

## Customizing Test Data

### Python Scripts

Edit the `TEST_DATA` dictionary:

```python
TEST_DATA = {
    "firstname": "Your Name",
    "lastname": "Your Surname",
    "email": "your.email@example.com",
    "phone": "0412345678",
    "address": "Your Address",
    "city": "Your City",
    "state": "NSW",  # VIC, QLD, WA, SA, TAS, ACT
    "zip": "2000",
    "dob": "01/01/1990",  # DD/MM/YYYY
    "occupation": "Your Occupation",
    "work_type": "TPD",  # TPD, WCC, WCC OCC, MVA, PIPA
}
```

### Node.js Script

Edit the `TEST_DATA` object in the same way.

---

## Field Mappings

The scripts expect these field names (adjust if your form uses different names):

| Field | Format | Required |
|-------|--------|----------|
| firstname | Text | Yes |
| lastname | Text | Yes |
| email | email@domain.com | Yes |
| phone | 04XXXXXXXX | Yes |
| address | Street address | Yes |
| city | City name | Yes |
| state | State code (NSW, VIC, etc) | Yes |
| zip | Postal code | Yes |
| dob | DD/MM/YYYY | Yes |
| occupation | Text | Yes |
| work_type | TPD, WCC, WCC OCC, MVA, PIPA | Yes |

---

## Troubleshooting

### "Chrome driver not found"

**Solution:** Download ChromeDriver matching your Chrome version
```bash
# Check your Chrome version: Chrome Menu → About Google Chrome
# Download from: https://chromedriver.chromium.org/
# Place in project directory or add to PATH
```

### "Field not found" warnings

**Cause:** Form field names don't match script field names

**Solution:** 
1. Open the form in browser
2. Right-click on field → Inspect
3. Look for `name="fieldname"` attribute
4. Update script to match

Example:
```python
# If form has name="client_first_name" instead of "firstname"
field = driver.find_element(By.NAME, "client_first_name")
```

### "Form submitted but no success message"

**This is normal** - The script waits 2-3 seconds. HubSpot submissions may take longer. Check:
1. Open ActionStep → verify contact created
2. Check Zap logs in Zapier for activity

### "Form not loading"

**Solutions:**
1. Check URL is correct
2. Try opening URL manually to verify it works
3. Add wait time: Change `time.sleep(1)` to `time.sleep(3)`
4. Check internet connection

---

## Validating Zap Execution

After running the script, verify the integration is working:

### Step 1: Check ActionStep
```
ActionStep → Matters → Search for "Test" or "Hubspot"
Confirm:
  ✓ Contact created with correct details
  ✓ Matter created with correct work type
  ✓ All custom fields populated
```

### Step 2: Check Zap Logs (Zapier)
```
Zapier → Zaps → Bush2BeachHubspotAS → View Zap runs
Look for:
  ✓ Step 1: HubSpot trigger executed
  ✓ Step 2: Contact search/created
  ✓ Step 3-13: Matter creation successful
  ✓ No errors or warnings
```

### Step 3: Verify Field Mapping
```
Compare data in:
  1. HubSpot form submission
  2. ActionStep contact details
  3. ActionStep matter details
  
Ensure all fields match correctly
```

---

## Advanced Options

### Headless Mode (No Browser Window)

```python
# Python - Uncomment this line in chrome_options:
chrome_options.add_argument("--headless")
```

```javascript
// Node.js - Change this line:
headless: true,  // Set to true for headless
```

### Custom Delays

```python
# Increase delay before form submission
time.sleep(3)  # Wait 3 seconds

# Increase delay between batch submissions
time.sleep(5)  # 5 seconds between forms
```

### Running Without Visual Feedback

```python
# Use --headless-new for Chrome 119+
chrome_options.add_argument("--headless=new")
```

---

## Testing Checklist

Before activating the Zap, complete this checklist:

- [ ] Run single form submission script
- [ ] Verify contact created in ActionStep
- [ ] Verify matter created with correct work type
- [ ] Check all custom fields are populated
- [ ] Verify HubSpot → ActionStep field mapping is correct
- [ ] Run batch script with all 5 work types
- [ ] Confirm 5 matters created in ActionStep (one per type)
- [ ] Check Zap logs for any errors
- [ ] Verify no duplicate contacts were created
- [ ] Test with real client contact details
- [ ] Confirm lawyers and firm assignments are correct
- [ ] Set up error monitoring/alerts
- [ ] Document any manual adjustments needed
- [ ] Schedule Zap activation with team
- [ ] Brief team on matter review process

---

## Performance Notes

- **Single submission:** ~10-15 seconds
- **Batch (5 submissions):** ~2-3 minutes
- **Rate limit:** Most forms allow 1 submission per 1-2 seconds

For high-volume testing (50+ submissions), consider:
- Adding longer delays between submissions
- Using headless mode to reduce overhead
- Spreading tests across multiple runs

---

## Support

If scripts aren't working:

1. **Verify form URL is correct** in script
2. **Check field names** match your HubSpot form (inspect element)
3. **Update timeout values** if forms load slowly
4. **Test manually** - submit form directly to ensure it works
5. **Check browser console** for JavaScript errors

For integration issues, refer to the main Zap documentation.
