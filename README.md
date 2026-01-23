# Street Outreach Data Collection App

A web application designed for volunteers conducting street outreach with homeless populations. This tool helps collect structured data that can be exported in a format compatible with HMIS (Homeless Management Information System) and Clarity software.

## Features

### Data Collection
- **Encounter Information**: Date, time, location, and volunteer details
- **Client Information**: Name, date of birth, demographics
- **Demographics**: Gender, race, ethnicity, veteran status
- **Housing Status**: Current living situation and homelessness duration
- **Services Provided**: Track all services delivered during outreach
- **Needs Assessment**: Identify immediate client needs
- **Medical Observations**: Document health concerns
- **Follow-up Tracking**: Flag cases requiring additional attention

### Data Management
- **Local Storage**: All data stored securely in browser (no internet required in field)
- **View Entries**: Review all collected encounters
- **Delete Entries**: Remove individual records as needed
- **Export to CSV**: Generate HMIS/Clarity compatible CSV files
- **Data Privacy**: All data stays local until exported

## Getting Started

### For Volunteers

1. **Open the App**: Open `index.html` in any web browser (Chrome, Firefox, Safari, Edge)
2. **Click "New Entry"**: Start a new encounter form
3. **Fill Required Fields**: Fields marked with * are required
4. **Save Entry**: Click "Save Entry" when complete
5. **Continue**: The form resets for the next encounter

### For Administrators

#### Exporting Data

1. Click **"Export to CSV"** button
2. CSV file downloads automatically with timestamp
3. Upload file to your HMIS/Clarity system

#### CSV Format

The exported file includes these columns:
- Entry ID, Timestamp
- Encounter details (date, time, location, volunteer)
- Client information (name, DOB, SSN last 4)
- Demographics (gender, race, ethnicity, veteran status)
- Housing status and duration
- Services provided and needs identified
- Medical concerns and notes
- Follow-up requirements

## Usage Tips

### Best Practices

1. **Complete Required Fields**: Minimum data needed for HMIS compliance
2. **Use Street Names**: If client prefers, use their street name/nickname
3. **Be Specific with Location**: Use landmarks or addresses
4. **Document Medical Concerns**: Any visible injuries or health issues
5. **Regular Exports**: Export data weekly or after each outreach session

### Privacy & Security

- **No Internet Required**: Works completely offline during data collection
- **Local Storage Only**: Data stored in browser until exported
- **Clear After Export**: Use "Clear All Data" after successful HMIS upload
- **Device Security**: Keep device password-protected
- **Limited SSN**: Only collect last 4 digits if needed

### Mobile Use

- Fully responsive design works on tablets and phones
- Touch-friendly checkboxes and inputs
- Can be saved to home screen as a web app

## Technical Details

### Technologies Used
- HTML5
- CSS3 (Responsive design)
- Vanilla JavaScript (No dependencies)
- LocalStorage API

### Browser Compatibility
- Chrome/Edge (recommended)
- Firefox
- Safari
- Any modern browser with LocalStorage support

### Installation

No installation required! Simply:
1. Download all files (index.html, styles.css, app.js)
2. Keep them in the same folder
3. Open index.html in a web browser

### Offline Use

The app works completely offline:
1. Open the app once while online
2. Bookmark or save to home screen
3. Use in field without internet connection
4. Export data when back online/at office

## HMIS/Clarity Integration

### Data Fields Included

The export includes standard HUD/HMIS data elements:
- Universal Data Elements (name, SSN, DOB, race, ethnicity, gender)
- Project Entry information
- Living situation at entry
- Services provided
- Health and disability screening indicators
- Client location

### Upload Process

1. **Export CSV**: Click export button in app
2. **Open HMIS/Clarity**: Log into your system
3. **Navigate to Import**: Find bulk upload/import feature
4. **Map Fields**: Match CSV columns to HMIS fields (first-time setup)
5. **Upload File**: Complete the import
6. **Verify**: Check that records imported correctly

### Field Mapping

Most HMIS/Clarity systems allow you to map CSV columns to their specific fields. Common mappings:

- `First Name` → Client First Name
- `Last Name` → Client Last Name
- `Date of Birth` → DOB
- `Current Living Situation` → Living Situation
- `Services Provided` → Service Transaction Type
- etc.

## Support & Customization

### Adding New Fields

To add custom fields:
1. Add HTML input in `index.html`
2. Collect value in `saveEntry()` function in `app.js`
3. Add to CSV headers and row in `exportToCSV()` function

### Changing Required Fields

In `index.html`, add or remove `required` attribute on input fields.

### Customizing Services List

Edit the checkbox values in the "Services Provided" fieldset in `index.html`.

## License

This is open source software provided as-is for community benefit.

## Version

Version 1.0 - January 2026

## Contact

For questions about HMIS integration, consult your HMIS system administrator or local CoC (Continuum of Care).

---

**Note**: This application stores sensitive personal information. Always follow your organization's privacy policies and HIPAA compliance requirements when collecting and handling client data.
