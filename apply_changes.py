import os
import re

base_dir = r"c:\Users\Ullas gowda\Downloads\JRS\Job-Recommendation-System-master"
index_file = os.path.join(base_dir, "templates", "index.html")
css_file = os.path.join(base_dir, "static", "css", "main.css")
js_file = os.path.join(base_dir, "static", "js", "main.js")

# 1. Update index.html
with open(index_file, "r", encoding="utf-8") as f:
    html = f.read()

# Add Backgrounds
html = html.replace("<body>\n    <div class=\"floor-grid\"></div>", "<body>\n    <div class=\"mesh-bg\"></div>\n    <div class=\"noise-bg\"></div>\n    <div class=\"floor-grid\"></div>")

# Replace nav with dock
nav_start = html.find("<nav>")
nav_end = html.find("</nav>") + 6
new_nav = """    <nav class="mac-dock" id="mac-dock">
        <a href="/" class="dock-item" data-tooltip="Nexus AI">
            <svg width="24" height="24" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M16 4L4 10V22L16 28L28 22V10L16 4Z" stroke="url(#logo_grad)" stroke-width="2.5" stroke-linejoin="round"/>
                <path d="M16 12V20M12 16H20" stroke="white" stroke-width="2" stroke-linecap="round"/>
            </svg>
        </a>
        <a href="#form-section" class="dock-item" data-tooltip="Analyze Profile">
            <svg width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M2 12h4l2-9 5 18 2-9h5"/></svg>
        </a>
        <a href="#results" class="dock-item" data-tooltip="Matches">
            <svg width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
        </a>
        <div class="dock-divider"></div>
        <div id="nav-right" style="display:flex; gap:0.5rem; align-items:center;">
            <a href="/login" class="dock-item" data-tooltip="Sign In">
                <svg width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
            </a>
        </div>
    </nav>"""
if nav_start != -1:
    html = html[:nav_start] + new_nav + html[nav_end:]

# Replace Domains with categorized tabs
domains_pattern = re.compile(r'<div class="domains-container">.*?</label>.*?<div class="domains-grid" id="domains-grid">.*?</div>\n            </div>', re.DOTALL)
new_domains = """<div class="domains-container">
                <div class="domains-header-flex">
                    <label style="font-size: 0.8rem; font-weight: 700; color: var(--text); text-transform: uppercase; letter-spacing: 1.5px;">Domains of Interest</label>
                    <div class="domain-tabs">
                        <button class="d-tab active" onclick="switchTab('engineering')">Engineering</button>
                        <button class="d-tab" onclick="switchTab('data')">Data & AI</button>
                        <button class="d-tab" onclick="switchTab('design')">Design</button>
                        <button class="d-tab" onclick="switchTab('business')">Business</button>
                    </div>
                </div>
                
                <div class="domains-grid active" id="tab-engineering">
                    <button class="domain-chip" onclick="toggleDomain(this, 'Front End')">Front End</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Back End')">Back End</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Full stack')">Full stack</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Mobile Developer')">Mobile Developer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Cloud Computing')">Cloud Computing</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'DevOps')">DevOps</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Information Security')">Security</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Network Engineer')">Network Engineer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Game developer')">Game Developer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'System Administrator')">SysAdmin</button>
                </div>
                <div class="domains-grid" id="tab-data" style="display:none;">
                    <button class="domain-chip" onclick="toggleDomain(this, 'Data Scientist')">Data Scientist</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Data Analyst')">Data Analyst</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Machine Learning Engineer')">ML Engineer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'AI Engineer')">AI Engineer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Data Engineer')">Data Engineer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Database Administrator(DBA)')">DBA</button>
                </div>
                <div class="domains-grid" id="tab-design" style="display:none;">
                    <button class="domain-chip" onclick="toggleDomain(this, 'UI/UX Designer')">UI/UX Designer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Product Designer')">Product Designer</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Graphic Designer')">Graphic</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Motion Designer')">Motion</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Designer')">Designer</button>
                </div>
                <div class="domains-grid" id="tab-business" style="display:none;">
                    <button class="domain-chip" onclick="toggleDomain(this, 'Product Manager')">Product Manager</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Business Intelligence Analyst')">BI Analyst</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Sales professional')">Sales</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'C-suite executive')">Executive</button>
                    <button class="domain-chip" onclick="toggleDomain(this, 'Digital Marketing Specialist')">Marketing</button>
                </div>
            </div>"""
html = domains_pattern.sub(new_domains, html)

# Replace loader
loader_start = html.find('<div id="loader"')
loader_end = html.find('</div>\n        </div>\n    </section>')
new_loader = """<div id="loader" style="display:none; margin-top:3rem;">
                <div class="scanner-container">
                    <div class="scanner-line"></div>
                    <div class="scanner-hologram"></div>
                    <div class="scanner-text-container">
                        <div class="scanner-text" id="scan-step-1">Initializing AI Engine...</div>
                        <div class="scanner-text" id="scan-step-2">Extracting Semantic Features...</div>
                        <div class="scanner-text" id="scan-step-3">Cross-referencing 75K+ listings...</div>
                        <div class="scanner-text" id="scan-step-4">Calculating Match Scores...</div>
                    </div>
                </div>
            </div>"""
if loader_start != -1:
    html = html[:loader_start] + new_loader + "\n" + html[loader_end:]

# Auth pattern
auth_pattern = re.compile(r'nr\.innerHTML = `.*?`;', re.DOTALL)
new_auth = """nr.innerHTML = `
                    <div class="dock-item dock-profile" data-tooltip="${u.name}">${u.name.charAt(0)}</div>
                    <a href="/history" class="dock-item" data-tooltip="History">
                        <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
                    </a>
                    <a href="/logout" class="dock-item" data-tooltip="Logout" style="color: #ef4444;">
                        <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/></svg>
                    </a>
                `;"""
html = auth_pattern.sub(new_auth, html)

# Functions
if "function switchTab(" not in html:
    html = html.replace("function toggleDomain(", "function switchTab(tId) {\n            document.querySelectorAll('.d-tab').forEach(b => b.classList.remove('active'));\n            event.target.classList.add('active');\n            document.querySelectorAll('.domains-grid').forEach(g => g.style.display = 'none');\n            document.getElementById('tab-' + tId).style.display = 'flex';\n        }\n\n        function toggleDomain(")

card_html = """c.innerHTML = `
                    <div class="card-inner-wrap">
                        <div class="card-top">
                            <div class="rank-badge">${i + 1}</div>
                            <div class="score-pill score-${j.score >= 90 ? 'high' : (j.score >= 70 ? 'med' : 'low')}">Match Score: ${j.score}%</div>
                        </div>
                        <div class="card-company">${j.company}</div>
                        <div class="card-title">${j.title}</div>
                        <div class="match-bar">
                            <div class="match-fill fill-${j.score >= 90 ? 'high' : (j.score >= 70 ? 'med' : 'low')}" style="width: 0%;"></div>
                        </div>
                        <div class="card-tags">
                            <span class="tag">📍 ${j.location}</span>
                            <span class="tag">💼 ${j.type.split(',')[0]}</span>
                        </div>
                        <div class="card-desc-accordion">
                            <div class="card-desc-preview">${(j.desc || '').substring(0, 120)}...</div>
                            <div class="card-desc-full" style="display:none;">${j.desc || 'No description provided.'}</div>
                            <button class="expand-btn" onclick="event.stopPropagation(); toggleAccordion(this)">Read More <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></button>
                        </div>
                        <div class="card-footer">
                            <button class="apply-portals-btn"
                                onclick="event.stopPropagation(); _openFromCard(${i})">
                                <svg width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path d="M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6M16 3h5v5M10 14 21 3"/></svg>
                                Apply Now
                            </button>
                        </div>
                    </div>`;"""

html = re.sub(r'c\.innerHTML = `.*?`;', card_html, html, flags=re.DOTALL)

accordion_js = """
        function toggleAccordion(btn) {
            const container = btn.closest('.card-desc-accordion');
            const full = container.querySelector('.card-desc-full');
            const preview = container.querySelector('.card-desc-preview');
            const card = container.closest('.job-card');
            
            if (full.style.display === 'none') {
                full.style.display = 'block';
                preview.style.display = 'none';
                btn.innerHTML = 'Show Less <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="transform: rotate(180deg)"><path d="M6 9l6 6 6-6"/></svg>';
                card.classList.add('expanded');
            } else {
                full.style.display = 'none';
                preview.style.display = 'block';
                btn.innerHTML = 'Read More <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg>';
                card.classList.remove('expanded');
            }
        }
"""
if "function toggleAccordion" not in html:
    html = html.replace("window._openFromCard =", accordion_js + "\n            window._openFromCard =")

getrec_pattern = re.compile(r'document\.getElementById\(\'loader\'\)\.style\.display = \'block\';.*?try \{', re.DOTALL)
new_getrec = """document.getElementById('loader').style.display = 'block';
            document.getElementById('results').style.display = 'none';
            
            const steps = [1, 2, 3, 4];
            steps.forEach(s => document.getElementById(`scan-step-${s}`).classList.remove('active'));
            let currentStep = 1;
            document.getElementById(`scan-step-${currentStep}`).classList.add('active');
            window.scanInterval = setInterval(() => {
                steps.forEach(s => document.getElementById(`scan-step-${s}`).classList.remove('active'));
                currentStep = currentStep < 4 ? currentStep + 1 : 1;
                document.getElementById(`scan-step-${currentStep}`).classList.add('active');
            }, 800);

            try {"""
html = getrec_pattern.sub(new_getrec, html)

finally_pattern = re.compile(r'finally \{\s*btn\.disabled = false;')
new_finally = """finally {
                clearInterval(window.scanInterval);
                btn.disabled = false;"""
html = finally_pattern.sub(new_finally, html)

with open(index_file, "w", encoding="utf-8") as f:
    f.write(html)

print("Updated index.html")


# 2. Update CSS
with open(css_file, "r", encoding="utf-8") as f:
    css = f.read()

# Font
css = css.replace("--font-main: 'Courier New', Courier, monospace;", "--font-main: 'Inter', sans-serif;")

# Append new styles
new_css_styles = """
/* ── MESH & NOISE BACKGROUND ── */
.mesh-bg {
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: radial-gradient(circle at 15% 50%, rgba(0, 229, 255, 0.08), transparent 50%),
                radial-gradient(circle at 85% 30%, rgba(124, 58, 237, 0.08), transparent 50%);
    z-index: -3;
    pointer-events: none;
    animation: meshBreath 10s ease-in-out infinite alternate;
}
@keyframes meshBreath {
    from { transform: scale(1); opacity: 0.8; }
    to { transform: scale(1.1); opacity: 1; }
}

.noise-bg {
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: url('data:image/svg+xml,%3Csvg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"%3E%3Cfilter id="noiseFilter"%3E%3CfeTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/%3E%3C/filter%3E%3Crect width="100%25" height="100%25" filter="url(%23noiseFilter)"/%3E%3C/svg%3E');
    opacity: 0.03;
    z-index: -2;
    pointer-events: none;
}

/* ── MAC-STYLE DOCK ── */
nav { display: none !important; } /* Hide old nav */

.mac-dock {
    position: fixed;
    bottom: 2rem;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    align-items: center;
    gap: 0.8rem;
    padding: 0.8rem 1rem;
    background: rgba(0, 10, 5, 0.65);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    box-shadow: 0 10px 40px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.1);
    z-index: 9999;
    transition: transform 0.3s;
}

.dock-item {
    position: relative;
    width: 46px;
    height: 46px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    background: rgba(255,255,255,0.03);
    color: var(--text);
    transition: all 0.2s cubic-bezier(0.2, 0.8, 0.2, 1);
    cursor: pointer;
    text-decoration: none;
    border: 1px solid transparent;
}

.dock-item:hover {
    background: rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.2);
    transform: scale(1.3) translateY(-10px);
    z-index: 10;
    box-shadow: 0 10px 20px rgba(0,0,0,0.3);
    color: var(--neon);
}

.dock-item[data-tooltip]::after {
    content: attr(data-tooltip);
    position: absolute;
    top: -40px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(0,0,0,0.8);
    color: #fff;
    padding: 0.4rem 0.8rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
    white-space: nowrap;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.2s;
    border: 1px solid rgba(255,255,255,0.1);
}
.dock-item:hover::after { opacity: 1; }

.dock-divider {
    width: 1px;
    height: 30px;
    background: rgba(255,255,255,0.1);
    margin: 0 0.2rem;
}

.dock-profile {
    background: rgba(0,229,255,0.1);
    border: 1px solid var(--neon);
    color: var(--neon);
    font-weight: bold;
    font-family: var(--font-heading);
    border-radius: 50%;
}

/* ── DOMAIN TABS ── */
.domains-header-flex {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
    gap: 1rem;
}

.domain-tabs {
    display: flex;
    background: rgba(0,0,0,0.4);
    padding: 0.3rem;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.05);
}

.d-tab {
    padding: 0.5rem 1.2rem;
    border-radius: 8px;
    background: transparent;
    border: none;
    color: var(--text-muted);
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s;
}

.d-tab.active {
    background: rgba(255,255,255,0.1);
    color: #fff;
    box-shadow: 0 2px 10px rgba(0,0,0,0.2);
}

.d-tab:hover:not(.active) { color: #fff; }

/* ── SCANNER LOADER ── */
.scanner-container {
    width: 100%;
    max-width: 400px;
    margin: 0 auto;
    background: rgba(0,10,0,0.6);
    border: 1px solid rgba(0,229,255,0.3);
    border-radius: 12px;
    padding: 2rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 30px rgba(0,229,255,0.1);
}

.scanner-line {
    position: absolute;
    top: 0; left: 0; right: 0; height: 3px;
    background: var(--neon);
    box-shadow: 0 0 15px var(--neon), 0 0 30px var(--neon);
    animation: scanLine 2s ease-in-out infinite alternate;
}

@keyframes scanLine {
    0% { top: 0; opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 1; }
    100% { top: 100%; opacity: 0; }
}

.scanner-hologram {
    width: 60px; height: 60px;
    margin: 0 auto 1.5rem;
    border-radius: 50%;
    border: 2px dashed rgba(0,229,255,0.5);
    animation: spin 4s linear infinite;
    position: relative;
}
.scanner-hologram::after {
    content:''; position:absolute; inset:5px;
    border-radius: 50%; border: 2px solid rgba(124,58,237,0.5);
    border-top-color: transparent; border-bottom-color: transparent;
    animation: spin 2s linear infinite reverse;
}

.scanner-text-container {
    height: 24px;
    position: relative;
    text-align: center;
}

.scanner-text {
    position: absolute;
    width: 100%;
    top: 0; left: 0;
    color: var(--neon);
    font-weight: 600;
    font-family: var(--font-main);
    font-size: 0.9rem;
    letter-spacing: 1px;
    opacity: 0;
    transform: translateY(10px);
    transition: all 0.3s ease;
}

.scanner-text.active {
    opacity: 1;
    transform: translateY(0);
}

/* ── ENHANCED JOB CARDS ── */
.job-card {
    background: linear-gradient(145deg, rgba(0,20,10,0.6) 0%, rgba(0,5,5,0.8) 100%);
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}

.score-high { color: #10b981; border-color: rgba(16,185,129,0.3); background: rgba(16,185,129,0.1); }
.score-med { color: #fbbf24; border-color: rgba(251,191,36,0.3); background: rgba(251,191,36,0.1); }
.score-low { color: #ef4444; border-color: rgba(239,68,68,0.3); background: rgba(239,68,68,0.1); }

.fill-high { background: linear-gradient(90deg, #10b981, #34d399); box-shadow: 0 0 10px rgba(16,185,129,0.5); }
.fill-med { background: linear-gradient(90deg, #f59e0b, #fbbf24); box-shadow: 0 0 10px rgba(251,191,36,0.5); }
.fill-low { background: linear-gradient(90deg, #ef4444, #f87171); box-shadow: 0 0 10px rgba(239,68,68,0.5); }

.expand-btn {
    background: transparent;
    border: none;
    color: var(--neon);
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    margin-top: 0.8rem;
    padding: 0;
}
.expand-btn:hover { text-decoration: underline; }

.job-card.expanded {
    grid-row: span 2;
}

/* Update Glass Card (Vision Pro style) */
.glass-card {
    background: rgba(0, 5, 2, 0.45);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-top: 1px solid rgba(255, 255, 255, 0.2);
    border-left: 1px solid rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(30px);
    -webkit-backdrop-filter: blur(30px);
    box-shadow: 0 25px 50px rgba(0,0,0,0.5), inset 0 0 0 1px rgba(255,255,255,0.05);
}

.input-field {
    background: rgba(0, 0, 0, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.1);
}
.input-field:focus {
    background: rgba(0, 0, 0, 0.6);
    border-color: var(--neon);
    box-shadow: 0 0 0 3px rgba(0,229,255,0.15);
}

.submit-btn {
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, rgba(0,229,255,0.15), rgba(124,58,237,0.15));
    border: 1px solid rgba(0,229,255,0.4);
}
.submit-btn::before {
    content: '';
    position: absolute;
    top: 0; left: -100%; width: 50%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transform: skewX(-20deg);
    transition: 0.5s;
}
.submit-btn:hover::before { left: 150%; }

"""

if "/* ── MESH & NOISE BACKGROUND ── */" not in css:
    css += new_css_styles

with open(css_file, "w", encoding="utf-8") as f:
    f.write(css)

print("Updated main.css")


# 3. Update main.js
with open(js_file, "r", encoding="utf-8") as f:
    js = f.read()

# Add macOS dock magnification logic if not present
dock_js = """
    // ── MAC-STYLE DOCK MAGNIFICATION ──
    const dockItems = document.querySelectorAll('.dock-item');
    if(dockItems.length > 0) {
        document.querySelector('.mac-dock').addEventListener('mousemove', e => {
            dockItems.forEach(item => {
                const rect = item.getBoundingClientRect();
                const x = e.clientX - (rect.left + rect.width / 2);
                const distance = Math.abs(x);
                const scale = 1 + Math.max(0, 1 - distance / 100) * 0.4;
                
                item.style.transform = `scale(${scale}) translateY(-${(scale - 1) * 20}px)`;
            });
        });
        
        document.querySelector('.mac-dock').addEventListener('mouseleave', () => {
            dockItems.forEach(item => {
                item.style.transform = `scale(1) translateY(0)`;
            });
        });
    }
"""
if "MAC-STYLE DOCK MAGNIFICATION" not in js:
    # insert before observer
    observer_idx = js.find("// ── Scroll Entrance Animations ──")
    if observer_idx != -1:
        js = js[:observer_idx] + dock_js + "\n    " + js[observer_idx:]
    else:
        js += dock_js

# Disable old scroll effect for nav since it's hidden
js = js.replace("const nav = document.querySelector('nav');", "const nav = document.querySelector('nav.old-nav');")

# Adjust tilt card logic to be less aggressive for the new HUD cards
js = js.replace("const rotateX = ((y - centerY) / centerY) * -15;\n        const rotateY = ((x - centerX) / centerX) * 15;", "const rotateX = ((y - centerY) / centerY) * -8;\n        const rotateY = ((x - centerX) / centerX) * 8;")

with open(js_file, "w", encoding="utf-8") as f:
    f.write(js)

print("Updated main.js")

