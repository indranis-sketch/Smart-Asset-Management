const API_BASE = '/api';
let token = localStorage.getItem('token');
let userRole = localStorage.getItem('role');

// Navigation
function showSection(id) {
    document.querySelectorAll('section').forEach(sec => sec.classList.add('hidden'));
    document.getElementById(id).classList.remove('hidden');
    document.getElementById(id).classList.add('active');
    
    if (id === 'dashboard-section') {
        loadDashboard();
    }
}

function showToast(msg) {
    const toast = document.getElementById('toast');
    toast.textContent = msg;
    toast.classList.remove('hidden');
    setTimeout(() => toast.classList.add('hidden'), 3000);
}

// Authentication
document.getElementById('register-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('register-email').value;
    const password = document.getElementById('register-password').value;
    
    try {
        const res = await fetch(`${API_BASE}/users/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        if (res.ok) {
            showToast('Registration successful! Please login.');
            showSection('login-section');
        } else {
            const data = await res.json();
            showToast(data.detail || 'Registration failed');
        }
    } catch (err) {
        showToast('Network error');
    }
});

document.getElementById('login-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    
    const formData = new URLSearchParams();
    formData.append('username', email);
    formData.append('password', password);
    
    try {
        const res = await fetch(`${API_BASE}/token`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
            body: formData
        });
        if (res.ok) {
            const data = await res.json();
            token = data.access_token;
            
            // Decode token to get role
            const payload = JSON.parse(atob(token.split('.')[1]));
            userRole = payload.role;
            
            localStorage.setItem('token', token);
            localStorage.setItem('role', userRole);
            
            showSection('dashboard-section');
            showToast('Logged in successfully!');
        } else {
            showToast('Invalid credentials');
        }
    } catch (err) {
        showToast('Network error');
    }
});

function logout() {
    token = null;
    userRole = null;
    localStorage.removeItem('token');
    localStorage.removeItem('role');
    showSection('login-section');
    showToast('Logged out');
}

// Dashboard Data
async function loadDashboard() {
    if (userRole === 'admin') {
        document.getElementById('admin-panel').classList.remove('hidden');
    } else {
        document.getElementById('admin-panel').classList.add('hidden');
    }
    await fetchAssets();
    await fetchBookings();
}

async function fetchAssets() {
    try {
        const res = await fetch(`${API_BASE}/assets/`);
        const assets = await res.json();
        const container = document.getElementById('assets-list');
        container.innerHTML = '';
        
        assets.forEach(asset => {
            const card = document.createElement('div');
            card.className = 'card';
            card.innerHTML = `
                <h4>${asset.name}</h4>
                <p>${asset.category} | Qty: ${asset.quantity}</p>
                <span class="badge">${asset.status}</span>
                <br><br>
                <button class="secondary-btn" onclick="bookAsset(${asset.id})">Book Asset</button>
            `;
            container.appendChild(card);
        });
    } catch (err) {
        console.error('Error fetching assets', err);
    }
}

async function fetchBookings() {
    if (!token) return;
    try {
        const res = await fetch(`${API_BASE}/bookings/`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const bookings = await res.json();
        const container = document.getElementById('bookings-list');
        container.innerHTML = '';
        
        bookings.forEach(b => {
            const card = document.createElement('div');
            card.className = 'card';
            
            let adminControls = '';
            if (userRole === 'admin' && b.status === 'Pending') {
                adminControls = `
                    <br><br>
                    <button class="secondary-btn" style="border-color: #4ade80; color: #4ade80" onclick="updateBookingStatus(${b.id}, 'Approved')">Approve</button>
                    <button class="secondary-btn" style="border-color: #f87171; color: #f87171; margin-left: 0.5rem" onclick="updateBookingStatus(${b.id}, 'Rejected')">Reject</button>
                `;
            } else if (userRole === 'admin' && b.status === 'Approved') {
                adminControls = `
                    <br><br>
                    <button class="secondary-btn" style="border-color: #94a3b8" onclick="updateBookingStatus(${b.id}, 'Returned')">Mark Returned</button>
                `;
            }
            
            card.innerHTML = `
                <h4>Booking #${b.id}</h4>
                <p>Asset ID: ${b.asset_id}</p>
                <p>Start: ${new Date(b.start_date).toLocaleDateString()}</p>
                <span class="badge">${b.status}</span>
                ${adminControls}
            `;
            container.appendChild(card);
        });
    } catch (err) {
        console.error('Error fetching bookings', err);
    }
}

async function updateBookingStatus(id, status) {
    try {
        const res = await fetch(`${API_BASE}/bookings/${id}/status?status=${status}`, {
            method: 'PUT',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        if (res.ok) {
            showToast(`Booking ${status}!`);
            fetchBookings();
        } else {
            showToast('Failed to update status');
        }
    } catch (err) {
        showToast('Network error');
    }
}

async function bookAsset(assetId) {
    if (!token) {
        showToast('Please login to book assets');
        return;
    }
    
    // Default to booking for 1 day from now
    const start_date = new Date().toISOString();
    const end_date = new Date(Date.now() + 86400000).toISOString();
    
    try {
        const res = await fetch(`${API_BASE}/bookings/`, {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ asset_id: assetId, start_date, end_date })
        });
        
        if (res.ok) {
            showToast('Booking successful!');
            fetchBookings();
        } else {
            const data = await res.json();
            showToast(data.detail || 'Booking failed');
        }
    } catch (err) {
        showToast('Network error');
    }
}

// Admin Add Asset
document.getElementById('create-asset-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    if (userRole !== 'admin') return;
    
    const name = document.getElementById('asset-name').value;
    const category = document.getElementById('asset-category').value;
    
    try {
        const res = await fetch(`${API_BASE}/assets/`, {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ name, category, quantity: 1, status: 'Available' })
        });
        if (res.ok) {
            showToast('Asset added successfully!');
            document.getElementById('create-asset-form').reset();
            fetchAssets();
        } else {
            showToast('Failed to add asset');
        }
    } catch (err) {
        showToast('Network error');
    }
});

// AI Demand Forecasting
async function fetchForecast() {
    if (userRole !== 'admin') return;
    
    try {
        const res = await fetch(`${API_BASE}/analytics/forecast`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        if (res.ok) {
            const data = await res.json();
            const container = document.getElementById('forecast-list');
            container.innerHTML = '';
            
            // Sort by highest demand
            data.forecasts.sort((a, b) => b.predicted_demand - a.predicted_demand);
            
            data.forecasts.forEach(f => {
                container.innerHTML += `
                    <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem; padding: 0.5rem; background: rgba(255,255,255,0.05); border-radius: 0.25rem;">
                        <span>${f.asset_name}</span>
                        <span style="color: var(--glow-3); font-weight: bold;">${f.predicted_demand} requests</span>
                    </div>
                `;
            });
            showToast('AI Forecast updated!');
        } else {
            showToast('Failed to load forecast');
        }
    } catch (err) {
        showToast('Error loading forecast');
    }
}

// Init check
if (token) {
    showSection('dashboard-section');
}
