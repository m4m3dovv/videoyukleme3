from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import time
from api.routers import auth, users, stats
from db.base import init_db
from core.logger import log
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    log.bind(type="api").info("Admin API started")
    yield
    # Shutdown
    log.bind(type="api").info("Admin API stopping")

app = FastAPI(
    title="Video Downloader Bot - Admin Panel",
    description="Telegram Video Downloader Bot Admin API",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    lifespan=lifespan
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    log.bind(type="api").info(f"{request.method} {request.url.path} - {response.status_code} - {process_time:.3f}s")
    return response

# Routerlər
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(stats.router)

@app.get("/", response_class=HTMLResponse)
async def admin_panel():
    """Admin panel HTML səhifəsi."""
    return HTMLResponse(content=ADMIN_HTML)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "Video Downloader Bot Admin API"}

ADMIN_HTML = """
<!DOCTYPE html>
<html lang="az">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Video Bot - Admin Panel</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: #0f172a; color: #e2e8f0; min-height: 100vh; }
        .login-container { display: flex; justify-content: center; align-items: center; min-height: 100vh; }
        .login-box { background: #1e293b; padding: 40px; border-radius: 16px; width: 400px; box-shadow: 0 25px 50px rgba(0,0,0,0.5); }
        .login-box h1 { text-align: center; margin-bottom: 8px; font-size: 24px; color: #60a5fa; }
        .login-box p { text-align: center; color: #94a3b8; margin-bottom: 30px; font-size: 14px; }
        .form-group { margin-bottom: 20px; }
        .form-group label { display: block; margin-bottom: 8px; color: #94a3b8; font-size: 14px; }
        .form-group input { width: 100%; padding: 12px 16px; background: #0f172a; border: 1px solid #334155; border-radius: 8px; color: #e2e8f0; font-size: 16px; outline: none; transition: border-color 0.2s; }
        .form-group input:focus { border-color: #60a5fa; }
        .btn { width: 100%; padding: 14px; background: #3b82f6; color: white; border: none; border-radius: 8px; font-size: 16px; cursor: pointer; transition: background 0.2s; }
        .btn:hover { background: #2563eb; }
        .error { color: #ef4444; text-align: center; margin-top: 16px; font-size: 14px; display: none; }
        .dashboard { display: none; }
        .header { background: #1e293b; padding: 16px 24px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #334155; }
        .header h1 { font-size: 20px; color: #60a5fa; }
        .logout-btn { background: #ef4444; color: white; border: none; padding: 8px 16px; border-radius: 6px; cursor: pointer; font-size: 14px; }
        .main { padding: 24px; max-width: 1200px; margin: 0 auto; }
        .stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; margin-bottom: 32px; }
        .stat-card { background: #1e293b; padding: 24px; border-radius: 12px; border: 1px solid #334155; }
        .stat-card .label { color: #94a3b8; font-size: 13px; margin-bottom: 8px; }
        .stat-card .value { font-size: 32px; font-weight: bold; color: #60a5fa; }
        .stat-card .sub { font-size: 12px; color: #64748b; margin-top: 4px; }
        .section { background: #1e293b; border-radius: 12px; border: 1px solid #334155; margin-bottom: 24px; overflow: hidden; }
        .section-header { padding: 16px 24px; border-bottom: 1px solid #334155; display: flex; justify-content: space-between; align-items: center; }
        .section-header h2 { font-size: 16px; color: #e2e8f0; }
        table { width: 100%; border-collapse: collapse; }
        th { padding: 12px 16px; text-align: left; font-size: 12px; color: #64748b; text-transform: uppercase; background: #0f172a; }
        td { padding: 12px 16px; border-top: 1px solid #1e293b; font-size: 14px; }
        tr:hover td { background: #0f172a; }
        .badge { padding: 4px 10px; border-radius: 20px; font-size: 12px; font-weight: 500; }
        .badge-green { background: #064e3b; color: #34d399; }
        .badge-red { background: #450a0a; color: #f87171; }
        .badge-yellow { background: #451a03; color: #fbbf24; }
        .action-btn { padding: 6px 12px; border-radius: 6px; border: none; cursor: pointer; font-size: 12px; margin: 2px; }
        .btn-block { background: #450a0a; color: #f87171; }
        .btn-unblock { background: #064e3b; color: #34d399; }
        .search-box { padding: 8px 16px; background: #0f172a; border: 1px solid #334155; border-radius: 8px; color: #e2e8f0; font-size: 14px; outline: none; width: 250px; }
        .platform-bar { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
        .platform-name { width: 100px; font-size: 13px; color: #94a3b8; }
        .bar-container { flex: 1; background: #0f172a; border-radius: 4px; height: 8px; overflow: hidden; }
        .bar-fill { height: 100%; border-radius: 4px; background: #3b82f6; transition: width 0.5s; }
        .platform-count { font-size: 13px; color: #60a5fa; width: 60px; text-align: right; }
        .loading { text-align: center; padding: 40px; color: #64748b; }
        .refresh-btn { background: #1e40af; color: white; border: none; padding: 8px 16px; border-radius: 6px; cursor: pointer; font-size: 13px; }
    </style>
</head>
<body>
    <div class="login-container" id="loginPage">
        <div class="login-box">
            <h1>🎬 Video Bot</h1>
            <p>Admin Panelə Giriş</p>
            <div class="form-group">
                <label>İstifadəçi adı</label>
                <input type="text" id="username" placeholder="admin" value="admin">
            </div>
            <div class="form-group">
                <label>Şifrə</label>
                <input type="password" id="password" placeholder="••••••••" onkeypress="if(event.key==='Enter')login()">
            </div>
            <button class="btn" onclick="login()">Daxil ol</button>
            <div class="error" id="loginError">Yanlış istifadəçi adı və ya şifrə!</div>
        </div>
    </div>

    <div class="dashboard" id="dashboard">
        <div class="header">
            <h1>🎬 Video Bot Admin Panel</h1>
            <div style="display:flex;gap:12px;align-items:center">
                <button class="refresh-btn" onclick="loadDashboard()">🔄 Yenilə</button>
                <button class="logout-btn" onclick="logout()">Çıxış</button>
            </div>
        </div>
        <div class="main">
            <div class="stats-grid" id="statsGrid"><div class="loading">Yüklənir...</div></div>
            <div class="section">
                <div class="section-header"><h2>📊 Platformalara görə statistika</h2></div>
                <div style="padding:24px" id="platformStats"><div class="loading">Yüklənir...</div></div>
            </div>
            <div class="section">
                <div class="section-header">
                    <h2>👥 İstifadəçilər</h2>
                    <input class="search-box" type="text" placeholder="Axtar..." id="searchInput" oninput="filterUsers()">
                </div>
                <div id="usersTable"><div class="loading">Yüklənir...</div></div>
            </div>
        </div>
    </div>

    <script>
        let token = localStorage.getItem('admin_token');
        let allUsers = [];

        if (token) showDashboard();

        async function login() {
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            try {
                const res = await fetch('/api/auth/login', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({username, password})
                });
                if (res.ok) {
                    const data = await res.json();
                    token = data.access_token;
                    localStorage.setItem('admin_token', token);
                    showDashboard();
                } else {
                    document.getElementById('loginError').style.display = 'block';
                }
            } catch(e) {
                document.getElementById('loginError').style.display = 'block';
            }
        }

        function logout() {
            localStorage.removeItem('admin_token');
            token = null;
            document.getElementById('dashboard').style.display = 'none';
            document.getElementById('loginPage').style.display = 'flex';
        }

        function showDashboard() {
            document.getElementById('loginPage').style.display = 'none';
            document.getElementById('dashboard').style.display = 'block';
            loadDashboard();
        }

        async function loadDashboard() {
            await Promise.all([loadStats(), loadUsers()]);
        }

        async function loadStats() {
            try {
                const res = await fetch('/api/stats/dashboard', {
                    headers: {'Authorization': `Bearer ${token}`}
                });
                if (res.status === 401) { logout(); return; }
                const data = await res.json();
                
                document.getElementById('statsGrid').innerHTML = `
                    <div class="stat-card"><div class="label">👥 Ümumi İstifadəçi</div><div class="value">${data.total_users}</div></div>
                    <div class="stat-card"><div class="label">✅ Aktiv İstifadəçi</div><div class="value">${data.active_users}</div></div>
                    <div class="stat-card"><div class="label">🚫 Bloklanmış</div><div class="value">${data.blocked_users}</div></div>
                    <div class="stat-card"><div class="label">📥 Ümumi Yükləmə</div><div class="value">${data.total_downloads}</div></div>
                    <div class="stat-card"><div class="label">📅 Bu gün</div><div class="value">${data.today_downloads}</div></div>
                    <div class="stat-card"><div class="label">📆 Son 7 gün</div><div class="value">${data.recent_downloads}</div></div>
                `;

                const platforms = data.platform_stats;
                const total = Object.values(platforms).reduce((a,b) => a+b, 0) || 1;
                const platformEmojis = {youtube:'🎥',instagram:'📸',pinterest:'📌',facebook:'👥',twitter:'🐦'};
                const platformNames = {youtube:'YouTube',instagram:'Instagram',pinterest:'Pinterest',facebook:'Facebook',twitter:'X (Twitter)'};
                
                document.getElementById('platformStats').innerHTML = Object.entries(platforms)
                    .sort((a,b) => b[1]-a[1])
                    .map(([p,c]) => `
                        <div class="platform-bar">
                            <div class="platform-name">${platformEmojis[p]||'🎬'} ${platformNames[p]||p}</div>
                            <div class="bar-container"><div class="bar-fill" style="width:${c/total*100}%"></div></div>
                            <div class="platform-count">${c}</div>
                        </div>
                    `).join('') || '<div style="color:#64748b;text-align:center;padding:20px">Hələ məlumat yoxdur</div>';
            } catch(e) { console.error(e); }
        }

        async function loadUsers() {
            try {
                const res = await fetch('/api/users/?per_page=100', {
                    headers: {'Authorization': `Bearer ${token}`}
                });
                if (res.status === 401) { logout(); return; }
                const data = await res.json();
                allUsers = data.users;
                renderUsers(allUsers);
            } catch(e) { console.error(e); }
        }

        function renderUsers(users) {
            if (!users.length) {
                document.getElementById('usersTable').innerHTML = '<div class="loading">İstifadəçi tapılmadı</div>';
                return;
            }
            document.getElementById('usersTable').innerHTML = `
                <table>
                    <thead><tr><th>ID</th><th>Ad Soyad</th><th>İstifadəçi adı</th><th>Yükləmə</th><th>Status</th><th>Qeydiyyat</th><th>Əməliyyat</th></tr></thead>
                    <tbody>
                    ${users.map(u => `
                        <tr>
                            <td><code>${u.telegram_id}</code></td>
                            <td>${u.full_name}</td>
                            <td>${u.username ? '@'+u.username : '-'}</td>
                            <td>${u.download_count}</td>
                            <td>${u.is_blocked ? '<span class="badge badge-red">Bloklanıb</span>' : '<span class="badge badge-green">Aktiv</span>'}</td>
                            <td>${new Date(u.registered_at).toLocaleDateString('az-AZ')}</td>
                            <td>
                                ${u.is_blocked 
                                    ? `<button class="action-btn btn-unblock" onclick="unblockUser(${u.telegram_id})">✅ Aktiv et</button>`
                                    : `<button class="action-btn btn-block" onclick="blockUser(${u.telegram_id})">🚫 Blokla</button>`}
                            </td>
                        </tr>
                    `).join('')}
                    </tbody>
                </table>
            `;
        }

        function filterUsers() {
            const q = document.getElementById('searchInput').value.toLowerCase();
            renderUsers(allUsers.filter(u => 
                u.full_name.toLowerCase().includes(q) || 
                (u.username && u.username.toLowerCase().includes(q)) ||
                String(u.telegram_id).includes(q)
            ));
        }

        async function blockUser(id) {
            if (!confirm(`İstifadəçi ${id} bloklanacaq. Davam?`)) return;
            const res = await fetch(`/api/users/${id}/block`, { method: 'POST', headers: {'Authorization': `Bearer ${token}`} });
            if (res.ok) { alert('İstifadəçi bloklandı!'); loadDashboard(); }
        }

        async function unblockUser(id) {
            if (!confirm(`İstifadəçi ${id} aktiv ediləcək. Davam?`)) return;
            const res = await fetch(`/api/users/${id}/unblock`, { method: 'POST', headers: {'Authorization': `Bearer ${token}`} });
            if (res.ok) { alert('İstifadəçi aktiv edildi!'); loadDashboard(); }
        }
    </script>
</body>
</html>
"""
