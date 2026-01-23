// Street Outreach Data Collection App
// Local storage key for storing entries
const STORAGE_KEY = 'outreach_entries';

// Initialize the app
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Set default date to today
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('encounterDate').value = today;

    // Set default time to now
    const now = new Date();
    const timeString = now.getHours().toString().padStart(2, '0') + ':' +
                       now.getMinutes().toString().padStart(2, '0');
    document.getElementById('encounterTime').value = timeString;

    // Update entry count
    updateEntryCount();

    // Event listeners
    document.getElementById('newEntryBtn').addEventListener('click', showEntryForm);
    document.getElementById('viewEntriesBtn').addEventListener('click', showEntriesList);
    document.getElementById('exportBtn').addEventListener('click', exportToCSV);
    document.getElementById('clearDataBtn').addEventListener('click', clearAllData);
    document.getElementById('cancelBtn').addEventListener('click', hideEntryForm);
    document.getElementById('clientForm').addEventListener('submit', saveEntry);
    document.getElementById('followUp').addEventListener('change', toggleFollowUpNotes);

    // Check if there are any entries and enable/disable export button
    const entries = getEntries();
    if (entries.length === 0) {
        document.getElementById('exportBtn').disabled = true;
    }
}

function showEntryForm() {
    document.getElementById('entryForm').style.display = 'block';
    document.getElementById('entriesList').style.display = 'none';
    document.getElementById('clientForm').reset();

    // Reset date and time to current
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('encounterDate').value = today;
    const now = new Date();
    const timeString = now.getHours().toString().padStart(2, '0') + ':' +
                       now.getMinutes().toString().padStart(2, '0');
    document.getElementById('encounterTime').value = timeString;

    // Scroll to top
    window.scrollTo(0, 0);
}

function hideEntryForm() {
    document.getElementById('entryForm').style.display = 'none';
}

function toggleFollowUpNotes() {
    const followUpValue = document.getElementById('followUp').value;
    const followUpNotesGroup = document.getElementById('followUpNotesGroup');
    followUpNotesGroup.style.display = followUpValue === 'Yes' ? 'block' : 'none';
}

function saveEntry(e) {
    e.preventDefault();

    // Collect form data
    const entry = {
        id: Date.now(),
        timestamp: new Date().toISOString(),

        // Encounter Information
        encounterDate: document.getElementById('encounterDate').value,
        encounterTime: document.getElementById('encounterTime').value,
        location: document.getElementById('location').value,
        volunteerName: document.getElementById('volunteerName').value,

        // Client Information
        firstName: document.getElementById('firstName').value,
        middleName: document.getElementById('middleName').value,
        lastName: document.getElementById('lastName').value,
        nickname: document.getElementById('nickname').value,
        dob: document.getElementById('dob').value,
        ssn: document.getElementById('ssn').value,

        // Demographics
        gender: document.getElementById('gender').value,
        race: document.getElementById('race').value,
        ethnicity: document.getElementById('ethnicity').value,
        veteran: document.getElementById('veteran').value,

        // Housing Status
        housingStatus: document.getElementById('housingStatus').value,
        lengthHomeless: document.getElementById('lengthHomeless').value,
        chronicHomeless: document.getElementById('chronicHomeless').value,

        // Services & Needs
        servicesProvided: getCheckedValues('service'),
        needsIdentified: getCheckedValues('need'),

        // Additional Information
        medicalConcerns: document.getElementById('medicalConcerns').value,
        notes: document.getElementById('notes').value,
        followUp: document.getElementById('followUp').value,
        followUpNotes: document.getElementById('followUpNotes').value
    };

    // Get existing entries
    const entries = getEntries();

    // Add new entry
    entries.push(entry);

    // Save to localStorage
    localStorage.setItem(STORAGE_KEY, JSON.stringify(entries));

    // Show success message
    showSuccessMessage('Entry saved successfully!');

    // Reset form and hide
    document.getElementById('clientForm').reset();
    hideEntryForm();

    // Update entry count
    updateEntryCount();

    // Enable export button
    document.getElementById('exportBtn').disabled = false;
}

function getCheckedValues(name) {
    const checkboxes = document.querySelectorAll(`input[name="${name}"]:checked`);
    return Array.from(checkboxes).map(cb => cb.value);
}

function getEntries() {
    const entriesJson = localStorage.getItem(STORAGE_KEY);
    return entriesJson ? JSON.parse(entriesJson) : [];
}

function updateEntryCount() {
    const entries = getEntries();
    document.getElementById('entryCount').textContent = entries.length;
}

function showEntriesList() {
    const entries = getEntries();
    const entriesContent = document.getElementById('entriesContent');

    if (entries.length === 0) {
        entriesContent.innerHTML = '<p style="text-align: center; color: #666; padding: 40px;">No entries yet. Click "New Entry" to add one.</p>';
    } else {
        entriesContent.innerHTML = entries.map(entry => createEntryCard(entry)).join('');

        // Add delete button listeners
        entries.forEach(entry => {
            const deleteBtn = document.getElementById(`delete-${entry.id}`);
            if (deleteBtn) {
                deleteBtn.addEventListener('click', () => deleteEntry(entry.id));
            }
        });
    }

    document.getElementById('entryForm').style.display = 'none';
    document.getElementById('entriesList').style.display = 'block';

    // Close button listener
    document.getElementById('closeEntriesBtn').addEventListener('click', () => {
        document.getElementById('entriesList').style.display = 'none';
    });

    window.scrollTo(0, 0);
}

function createEntryCard(entry) {
    const date = new Date(entry.timestamp);
    const formattedDate = date.toLocaleDateString() + ' ' + date.toLocaleTimeString();

    return `
        <div class="entry-card">
            <div class="entry-header">
                <div class="entry-title">${entry.firstName} ${entry.lastName}${entry.nickname ? ' "' + entry.nickname + '"' : ''}</div>
                <div class="entry-date">${formattedDate}</div>
            </div>
            <div class="entry-content">
                <div class="entry-field">
                    <div class="entry-field-label">Encounter Date</div>
                    <div class="entry-field-value">${entry.encounterDate} ${entry.encounterTime || ''}</div>
                </div>
                <div class="entry-field">
                    <div class="entry-field-label">Location</div>
                    <div class="entry-field-value">${entry.location}</div>
                </div>
                <div class="entry-field">
                    <div class="entry-field-label">Volunteer</div>
                    <div class="entry-field-value">${entry.volunteerName}</div>
                </div>
                ${entry.dob ? `
                <div class="entry-field">
                    <div class="entry-field-label">Date of Birth</div>
                    <div class="entry-field-value">${entry.dob}</div>
                </div>
                ` : ''}
                ${entry.gender ? `
                <div class="entry-field">
                    <div class="entry-field-label">Gender</div>
                    <div class="entry-field-value">${entry.gender}</div>
                </div>
                ` : ''}
                ${entry.veteran ? `
                <div class="entry-field">
                    <div class="entry-field-label">Veteran</div>
                    <div class="entry-field-value">${entry.veteran}</div>
                </div>
                ` : ''}
                <div class="entry-field">
                    <div class="entry-field-label">Living Situation</div>
                    <div class="entry-field-value">${entry.housingStatus}</div>
                </div>
                ${entry.lengthHomeless ? `
                <div class="entry-field">
                    <div class="entry-field-label">Length Homeless</div>
                    <div class="entry-field-value">${entry.lengthHomeless}</div>
                </div>
                ` : ''}
                ${entry.servicesProvided.length > 0 ? `
                <div class="entry-field" style="grid-column: 1/-1;">
                    <div class="entry-field-label">Services Provided</div>
                    <div class="entry-field-value">${entry.servicesProvided.join(', ')}</div>
                </div>
                ` : ''}
                ${entry.needsIdentified.length > 0 ? `
                <div class="entry-field" style="grid-column: 1/-1;">
                    <div class="entry-field-label">Needs Identified</div>
                    <div class="entry-field-value">${entry.needsIdentified.join(', ')}</div>
                </div>
                ` : ''}
                ${entry.medicalConcerns ? `
                <div class="entry-field" style="grid-column: 1/-1;">
                    <div class="entry-field-label">Medical Concerns</div>
                    <div class="entry-field-value">${entry.medicalConcerns}</div>
                </div>
                ` : ''}
                ${entry.notes ? `
                <div class="entry-field" style="grid-column: 1/-1;">
                    <div class="entry-field-label">Notes</div>
                    <div class="entry-field-value">${entry.notes}</div>
                </div>
                ` : ''}
                ${entry.followUp === 'Yes' ? `
                <div class="entry-field" style="grid-column: 1/-1;">
                    <div class="entry-field-label">Follow-up Needed</div>
                    <div class="entry-field-value">${entry.followUpNotes || 'Yes'}</div>
                </div>
                ` : ''}
            </div>
            <div class="entry-actions">
                <button id="delete-${entry.id}" class="btn btn-danger btn-small">Delete Entry</button>
            </div>
        </div>
    `;
}

function deleteEntry(id) {
    if (confirm('Are you sure you want to delete this entry? This cannot be undone.')) {
        let entries = getEntries();
        entries = entries.filter(entry => entry.id !== id);
        localStorage.setItem(STORAGE_KEY, JSON.stringify(entries));
        updateEntryCount();
        showEntriesList();

        if (entries.length === 0) {
            document.getElementById('exportBtn').disabled = true;
        }
    }
}

function clearAllData() {
    if (confirm('Are you sure you want to clear ALL data? This will delete all saved entries and cannot be undone.')) {
        if (confirm('This is your final warning. All data will be permanently deleted. Continue?')) {
            localStorage.removeItem(STORAGE_KEY);
            updateEntryCount();
            document.getElementById('exportBtn').disabled = true;
            document.getElementById('entriesList').style.display = 'none';
            showSuccessMessage('All data has been cleared.');
        }
    }
}

function exportToCSV() {
    const entries = getEntries();

    if (entries.length === 0) {
        alert('No entries to export.');
        return;
    }

    // Define CSV headers based on HMIS/Clarity standard fields
    const headers = [
        'Entry ID',
        'Entry Timestamp',
        'Encounter Date',
        'Encounter Time',
        'Location',
        'Volunteer Name',
        'First Name',
        'Middle Name',
        'Last Name',
        'Nickname',
        'Date of Birth',
        'SSN (Last 4)',
        'Gender',
        'Race',
        'Ethnicity',
        'Veteran Status',
        'Current Living Situation',
        'Length of Time Homeless',
        'Chronically Homeless',
        'Services Provided',
        'Needs Identified',
        'Medical Concerns',
        'Additional Notes',
        'Follow-up Required',
        'Follow-up Details'
    ];

    // Create CSV content
    let csvContent = headers.join(',') + '\n';

    entries.forEach(entry => {
        const row = [
            entry.id,
            entry.timestamp,
            escapeCSV(entry.encounterDate),
            escapeCSV(entry.encounterTime),
            escapeCSV(entry.location),
            escapeCSV(entry.volunteerName),
            escapeCSV(entry.firstName),
            escapeCSV(entry.middleName),
            escapeCSV(entry.lastName),
            escapeCSV(entry.nickname),
            escapeCSV(entry.dob),
            escapeCSV(entry.ssn),
            escapeCSV(entry.gender),
            escapeCSV(entry.race),
            escapeCSV(entry.ethnicity),
            escapeCSV(entry.veteran),
            escapeCSV(entry.housingStatus),
            escapeCSV(entry.lengthHomeless),
            escapeCSV(entry.chronicHomeless),
            escapeCSV(entry.servicesProvided.join('; ')),
            escapeCSV(entry.needsIdentified.join('; ')),
            escapeCSV(entry.medicalConcerns),
            escapeCSV(entry.notes),
            escapeCSV(entry.followUp),
            escapeCSV(entry.followUpNotes)
        ];

        csvContent += row.join(',') + '\n';
    });

    // Create download link
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);

    // Generate filename with timestamp
    const timestamp = new Date().toISOString().split('T')[0];
    const filename = `street_outreach_data_${timestamp}.csv`;

    link.setAttribute('href', url);
    link.setAttribute('download', filename);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

    showSuccessMessage(`Exported ${entries.length} entries to ${filename}`);
}

function escapeCSV(value) {
    if (value === null || value === undefined) {
        return '';
    }

    // Convert to string
    value = String(value);

    // If value contains comma, newline, or quotes, wrap in quotes and escape quotes
    if (value.includes(',') || value.includes('\n') || value.includes('"')) {
        value = '"' + value.replace(/"/g, '""') + '"';
    }

    return value;
}

function showSuccessMessage(message) {
    // Remove any existing messages
    const existingMsg = document.querySelector('.success-message');
    if (existingMsg) {
        existingMsg.remove();
    }

    // Create new message
    const messageDiv = document.createElement('div');
    messageDiv.className = 'success-message';
    messageDiv.textContent = message;

    // Insert at top of container
    const container = document.querySelector('.container');
    container.insertBefore(messageDiv, container.firstChild);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        messageDiv.style.transition = 'opacity 0.5s';
        messageDiv.style.opacity = '0';
        setTimeout(() => messageDiv.remove(), 500);
    }, 5000);

    // Scroll to top to see message
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
