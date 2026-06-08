// Shared sidebar HTML — injected into every page
function renderSidebar(activePage) {
  const isRoot = !window.location.pathname.includes('/pages/');
  const base = isRoot ? 'pages/' : '';
  const rootBase = isRoot ? '' : '../';

  const html = `
  <div class="sidebar-overlay" id="sidebarOverlay"></div>
  <aside class="sidebar" id="sidebar">
    <div class="sidebar-logo">
      <div class="logo-icon">
        <svg width="20" height="20" fill="none" stroke="white" stroke-width="2" viewBox="0 0 24 24">
          <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
          <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
          <line x1="12" y1="22.08" x2="12" y2="12"/>
        </svg>
      </div>
      <span>PatelStock</span>
    </div>

    <nav class="sidebar-nav">
      <div class="nav-section">Main</div>
      <a class="nav-item ${activePage==='dashboard'?'active':''}" href="${rootBase}dashboard.html" data-page="dashboard">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
        Dashboard
      </a>
      <a class="nav-item ${activePage==='products'?'active':''}" href="${base}products.html" data-page="products">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M21 16V8a2 2 0 00-1-1.73l-7-4a2 2 0 00-2 0l-7 4A2 2 0 003 8v8a2 2 0 001 1.73l7 4a2 2 0 002 0l7-4A2 2 0 0021 16z"/></svg>
        Products
      </a>
      <a class="nav-item ${activePage==='stock'?'active':''}" href="${base}stock.html" data-page="stock">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
        Stock
      </a>

      <div class="nav-section">Operations</div>
      <a class="nav-item ${activePage==='receipts'?'active':''}" href="${base}receipts.html" data-page="receipts">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><polyline points="8 17 12 21 16 17"/><line x1="12" y1="3" x2="12" y2="21"/></svg>
        Receipts
      </a>
      <a class="nav-item ${activePage==='deliveries'?'active':''}" href="${base}deliveries.html" data-page="deliveries">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><polyline points="16 7 12 3 8 7"/><line x1="12" y1="21" x2="12" y2="3"/></svg>
        Deliveries
      </a>
      <a class="nav-item ${activePage==='history'?'active':''}" href="${base}history.html" data-page="history">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><polyline points="12 8 12 12 14 14"/><path d="M3.05 11a9 9 0 1 0 .5-4"/><polyline points="3 3 3 7 7 7"/></svg>
        Move History
      </a>

      <div class="nav-section">Settings</div>
      <a class="nav-item ${activePage==='warehouses'?'active':''}" href="${base}warehouses.html" data-page="warehouses">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
        Warehouses
      </a>
      <a class="nav-item ${activePage==='locations'?'active':''}" href="${base}locations.html" data-page="locations">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>
        Locations
      </a>
    </nav>

    <div class="sidebar-footer">
      <div class="user-info">
        <div class="user-avatar" id="sidebarAvatar">U</div>
        <div class="user-details">
          <div class="user-name" id="sidebarUsername">User</div>
          <div class="user-role">Inventory Manager</div>
        </div>
        <button class="logout-btn" onclick="doLogout()" title="Logout">
          <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
        </button>
      </div>
    </div>
  </aside>`;
  document.getElementById('sidebarMount').innerHTML = html;
  setupSidebar();
}
