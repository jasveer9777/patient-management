// ============================================
// CONFIGURATION
// ============================================

// Base URL of your FastAPI backend server
const API_BASE_URL = 'http://localhost:8000';

// ============================================
// HELPER FUNCTIONS
// ============================================

/**
 * Display response data in the specified container
 * @param {string} elementId - The ID of the container element
 * @param {object} data - The data to display
 * @param {boolean} isError - Whether this is an error message
 */
function displayResponse(elementId, data, isError = false) {
    const element = document.getElementById(elementId);
    element.className = 'response-container ' + (isError ? 'error' : 'success');
    element.textContent = JSON.stringify(data, null, 2);
}

/**
 * Show loading state in the specified container
 * @param {string} elementId - The ID of the container element
 */
function showLoading(elementId) {
    const element = document.getElementById(elementId);
    element.className = 'response-container loading';
    element.textContent = 'Loading...';
}

// ============================================
// SECTION 1: Simple GET Requests
// ============================================

/**
 * Fetch the home/welcome message from the API
 */
async function getHome() {
    showLoading('response1');
    try {
        // fetch() is the modern way to make HTTP requests in JavaScript
        // It returns a Promise that resolves to the Response object
        const response = await fetch(`${API_BASE_URL}/`);
        
        // Convert the response to JSON format
        const data = await response.json();
        
        // Display the data
        displayResponse('response1', data);
    } catch (error) {
        displayResponse('response1', { error: error.message }, true);
    }
}

/**
 * Fetch the about information from the API
 */
async function getAbout() {
    showLoading('response1');
    try {
        const response = await fetch(`${API_BASE_URL}/about`);
        const data = await response.json();
        displayResponse('response1', data);
    } catch (error) {
        displayResponse('response1', { error: error.message }, true);
    }
}

/**
 * Fetch all patients from the API
 */
async function viewAllPatients() {
    showLoading('response1');
    try {
        const response = await fetch(`${API_BASE_URL}/view`);
        const data = await response.json();
        displayResponse('response1', data);
    } catch (error) {
        displayResponse('response1', { error: error.message }, true);
    }
}

// ============================================
// SECTION 2: GET with Path Parameters
// ============================================

/**
 * Fetch a specific patient by their ID
 * Path parameters are part of the URL: /patient/{patient_id}
 */
async function getPatientById() {
    showLoading('response2');
    try {
        // Get the patient ID from the input field
        const patientId = document.getElementById('patientId').value;
        
        // Validate input
        if (!patientId) {
            throw new Error('Please enter a patient ID');
        }
        
        // Include the patient ID in the URL path
        const response = await fetch(`${API_BASE_URL}/patient/${patientId}`);
        
        if (!response.ok) {
            throw new Error(`Patient not found (Status: ${response.status})`);
        }
        
        const data = await response.json();
        displayResponse('response2', data);
    } catch (error) {
        displayResponse('response2', { error: error.message }, true);
    }
}

// ============================================
// SECTION 3: GET with Query Parameters
// ============================================

/**
 * Fetch sorted patient list based on specified criteria
 * Query parameters are added to URL: /sort?sort_by=height&order=asc
 */
async function sortPatients() {
    showLoading('response3');
    try {
        // Get the values from the select dropdowns
        const sortBy = document.getElementById('sortBy').value;
        const order = document.getElementById('order').value;
        
        // Build the query string: ?key1=value1&key2=value2
        // URLSearchParams makes it easy to create query strings
        const params = new URLSearchParams({
            sort_by: sortBy,
            order: order
        });
        
        // Append the query string to the URL
        const response = await fetch(`${API_BASE_URL}/sort?${params}`);
        
        if (!response.ok) {
            throw new Error(`Failed to sort patients (Status: ${response.status})`);
        }
        
        const data = await response.json();
        displayResponse('response3', data);
    } catch (error) {
        displayResponse('response3', { error: error.message }, true);
    }
}

// ============================================
// SECTION 4: POST Request (Create)
// ============================================

/**
 * Create a new patient record
 * POST sends data in the request body as JSON
 */
async function createPatient() {
    showLoading('response4');
    try {
        // Collect all the form data
        const patientData = {
            id: document.getElementById('newPatientId').value,
            name: document.getElementById('newPatientName').value,
            city: document.getElementById('newPatientCity').value,
            age: parseInt(document.getElementById('newPatientAge').value),
            gender: document.getElementById('newPatientGender').value,
            height: parseFloat(document.getElementById('newPatientHeight').value),
            weight: parseFloat(document.getElementById('newPatientWeight').value)
        };
        
        // Validate required fields
        if (!patientData.id || !patientData.name || !patientData.city || 
            !patientData.age || !patientData.height || !patientData.weight) {
            throw new Error('Please fill in all required fields');
        }
        
        // POST request configuration
        const response = await fetch(`${API_BASE_URL}/create`, {
            method: 'POST',  // Specify the HTTP method
            headers: {
                'Content-Type': 'application/json'  // Tell server we're sending JSON
            },
            body: JSON.stringify(patientData)  // Convert JS object to JSON string
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to create patient');
        }
        
        displayResponse('response4', data);
        
        // Clear the form after successful creation
        document.getElementById('newPatientId').value = '';
        document.getElementById('newPatientName').value = '';
        document.getElementById('newPatientCity').value = '';
        document.getElementById('newPatientAge').value = '';
        document.getElementById('newPatientHeight').value = '';
        document.getElementById('newPatientWeight').value = '';
        
    } catch (error) {
        displayResponse('response4', { error: error.message }, true);
    }
}

// ============================================
// SECTION 5: PUT Request (Update)
// ============================================

/**
 * Update an existing patient's information
 * PUT sends updated data in the request body
 * Only the fields with values will be updated
 */
async function updatePatient() {
    showLoading('response5');
    try {
        const patientId = document.getElementById('updatePatientId').value;
        
        // Validate patient ID
        if (!patientId) {
            throw new Error('Please enter a patient ID to update');
        }
        
        // Build the update object - only include fields that have values
        const updateData = {};
        
        const name = document.getElementById('updatePatientName').value;
        if (name) updateData.name = name;
        
        const city = document.getElementById('updatePatientCity').value;
        if (city) updateData.city = city;
        
        const age = document.getElementById('updatePatientAge').value;
        if (age) updateData.age = parseInt(age);
        
        const weight = document.getElementById('updatePatientWeight').value;
        if (weight) updateData.weight = parseFloat(weight);
        
        // Check if at least one field is provided
        if (Object.keys(updateData).length === 0) {
            throw new Error('Please provide at least one field to update');
        }
        
        // PUT request configuration
        const response = await fetch(`${API_BASE_URL}/edit/${patientId}`, {
            method: 'PUT',  // Use PUT method for updates
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(updateData)
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to update patient');
        }
        
        displayResponse('response5', data);
        
        // Clear the form after successful update
        document.getElementById('updatePatientId').value = '';
        document.getElementById('updatePatientName').value = '';
        document.getElementById('updatePatientCity').value = '';
        document.getElementById('updatePatientAge').value = '';
        document.getElementById('updatePatientWeight').value = '';
        
    } catch (error) {
        displayResponse('response5', { error: error.message }, true);
    }
}

// ============================================
// SECTION 6: DELETE Request
// ============================================

/**
 * Delete a patient record
 * DELETE method with patient ID in the URL
 */
async function deletePatient() {
    showLoading('response6');
    try {
        const patientId = document.getElementById('deletePatientId').value;
        
        // Validate patient ID
        if (!patientId) {
            throw new Error('Please enter a patient ID to delete');
        }
        
        // Confirm before deleting
        if (!confirm(`Are you sure you want to delete patient ${patientId}? This action cannot be undone!`)) {
            displayResponse('response6', { message: 'Deletion cancelled by user' });
            return;
        }
        
        // DELETE request configuration
        const response = await fetch(`${API_BASE_URL}/delete/${patientId}`, {
            method: 'DELETE'  // Use DELETE method
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to delete patient');
        }
        
        displayResponse('response6', data);
        
        // Clear the input field after successful deletion
        document.getElementById('deletePatientId').value = '';
        
    } catch (error) {
        displayResponse('response6', { error: error.message }, true);
    }
}

// ============================================
// SECTION 7: Router Endpoints
// ============================================

/**
 * Get list of users from the users router
 * Router prefix: /users
 */
async function listUsers() {
    showLoading('response7');
    try {
        // Router with prefix /users
        const response = await fetch(`${API_BASE_URL}/users/`);
        const data = await response.json();
        displayResponse('response7', data);
    } catch (error) {
        displayResponse('response7', { error: error.message }, true);
    }
}

/**
 * Get forecast data from the forecasting router
 * Router prefix: /forecasting
 */
async function getForecast() {
    showLoading('response7');
    try {
        // Router with prefix /forecasting
        const response = await fetch(`${API_BASE_URL}/forecasting/`);
        const data = await response.json();
        displayResponse('response7', data);
    } catch (error) {
        displayResponse('response7', { error: error.message }, true);
    }
}

/**
 * Trigger model training via the forecasting router
 * POST request to router endpoint
 */
async function trainForecast() {
    showLoading('response7');
    try {
        // POST to router endpoint
        const response = await fetch(`${API_BASE_URL}/forecasting/train`, {
            method: 'POST'
        });
        const data = await response.json();
        displayResponse('response7', data);
    } catch (error) {
        displayResponse('response7', { error: error.message }, true);
    }
}

// ============================================
// INITIALIZATION
// ============================================

console.log('✅ API JavaScript loaded successfully!');
console.log(`📡 Backend API URL: ${API_BASE_URL}`);
console.log('🚀 Ready to make API calls!');
