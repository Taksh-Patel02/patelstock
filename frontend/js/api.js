function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const API = {
    async get(url) {
        const res = await fetch(url);
        if (!res.ok) throw new Error(await res.text());
        return res.json();
    },
    async post(url, data) {
        const csrf = getCookie('csrftoken');
        const headers = { 'Content-Type': 'application/json' };
        if (csrf) headers['X-CSRFToken'] = csrf;
        
        const res = await fetch(url, {
            method: 'POST',
            headers,
            body: JSON.stringify(data)
        });
        const json = await res.json();
        if (!res.ok) throw new Error(json.error || json.detail || 'Request failed');
        return json;
    },
    async put(url, data) {
        const csrf = getCookie('csrftoken');
        const headers = { 'Content-Type': 'application/json' };
        if (csrf) headers['X-CSRFToken'] = csrf;

        const res = await fetch(url, {
            method: 'PUT',
            headers,
            body: JSON.stringify(data)
        });
        const json = await res.json();
        if (!res.ok) throw new Error(json.error || json.detail || 'Request failed');
        return json;
    },
    async delete(url) {
        const csrf = getCookie('csrftoken');
        const headers = {};
        if (csrf) headers['X-CSRFToken'] = csrf;

        const res = await fetch(url, { method: 'DELETE', headers });
        if (!res.ok) throw new Error('Delete failed');
        return true;
    }
};

// Toast notification
function showToast(msg, type = 'default') {
    let toast = document.getElementById('globalToast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'globalToast';
        toast.className = 'toast';
        document.body.appendChild(toast);
    }
    toast.textContent = msg;
    toast.className = `toast ${type}`;
    toast.classList.add('show');
    clearTimeout(toast._timer);
    toast._timer = setTimeout(() => toast.classList.remove('show'), 3500);
}

// Auth guard — include on every protected page
async function authGuard() {
    try {
        const data = await API.get('/api/me/');
        if (!data.authenticated) throw new Error();
        // Set username in sidebar
        const el = document.getElementById('sidebarUsername');
        if (el) el.textContent = data.user.username;
        const av = document.getElementById('sidebarAvatar');
        if (av) av.textContent = data.user.username[0].toUpperCase();
    } catch {
        window.location.href = '/';
    }
}

// Logout
async function doLogout() {
    const csrf = getCookie('csrftoken');
    const headers = {};
    if (csrf) headers['X-CSRFToken'] = csrf;
    await fetch('/api/logout/', { method: 'POST', headers });
    window.location.href = '/';
}

// Mobile sidebar
function setupSidebar() {
    const toggle = document.getElementById('mobileToggle');
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebarOverlay');
    if (toggle && sidebar && overlay) {
        toggle.addEventListener('click', () => {
            sidebar.classList.toggle('open');
            overlay.classList.toggle('show');
        });
        overlay.addEventListener('click', () => {
            sidebar.classList.remove('open');
            overlay.classList.remove('show');
        });
    }
}

// Mark active nav item
function setActiveNav(page) {
    document.querySelectorAll('.nav-item').forEach(el => {
        el.classList.toggle('active', el.dataset.page === page);
    });
}
