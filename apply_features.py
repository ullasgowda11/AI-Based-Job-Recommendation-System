import os
import re

html_path = r"c:\Users\Ullas gowda\Downloads\JRS\Job-Recommendation-System-master\templates\index.html"
css_path = r"c:\Users\Ullas gowda\Downloads\JRS\Job-Recommendation-System-master\static\css\main.css"

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

# 1. Add Light Mode toggle to dock
light_toggle = """<a href="#" class="dock-item" data-tooltip="Toggle Theme" onclick="toggleTheme(event)">
            <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </a>"""
if "toggleTheme(event)" not in html:
    html = html.replace('<nav class="mac-dock">', f'<nav class="mac-dock">\\n        {light_toggle}')

# 2. Add Saved Jobs dock item
saved_toggle = """<a href="#" class="dock-item" data-tooltip="Saved Jobs" onclick="openSavedJobs(event)">
            <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
        </a>"""
if "openSavedJobs(event)" not in html:
    html = html.replace('<nav class="mac-dock">', f'<nav class="mac-dock">\\n        {saved_toggle}')


# 3. Replace Skills Input with Interactive Chips
skills_input_orig = '<input type="text" id="inp-skills" class="glass-input" placeholder="e.g. Python, React, Data Analysis" autocomplete="off" />'
skills_input_new = """
<div class="skills-chip-container glass-input" id="skills-container" onclick="document.getElementById('inp-skills-visual').focus()">
    <div id="skills-chips"></div>
    <input type="text" id="inp-skills-visual" placeholder="Type a skill and press Enter or Comma..." autocomplete="off" style="border:none; background:transparent; color:inherit; outline:none; flex-grow:1; min-width:150px; font-family:inherit; font-size:inherit; padding:0;" />
</div>
<input type="hidden" id="inp-skills" value="" />
"""
if "skills-chip-container" not in html:
    html = html.replace(skills_input_orig, skills_input_new)

# 4. Add Modals to body
modals = """
<!-- Resume Parsing Overlay -->
<div id="parsing-overlay" style="display:none; position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.85); z-index:9999; backdrop-filter:blur(10px); flex-direction:column; align-items:center; justify-content:center; color:var(--neon);">
    <h2 style="font-family:'Orbitron', sans-serif; font-size:2rem; margin-bottom:1rem; letter-spacing:2px;">AI NER EXTRACTION</h2>
    <div id="parsing-term" style="width:80%; max-width:600px; height:300px; background:rgba(0,0,0,0.5); border:1px solid var(--neon); border-radius:8px; padding:1rem; font-family:monospace; font-size:0.9rem; overflow:hidden; display:flex; flex-direction:column; align-items:flex-start;"></div>
</div>

<!-- Saved Jobs Modal -->
<div id="saved-modal" style="display:none; position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.6); z-index:9998; backdrop-filter:blur(8px); align-items:center; justify-content:center;">
    <div style="background:var(--glass-bg); border:1px solid var(--border); border-radius:16px; padding:2rem; width:90%; max-width:800px; max-height:80vh; overflow-y:auto; position:relative; box-shadow:0 10px 40px rgba(0,0,0,0.5);">
        <button onclick="document.getElementById('saved-modal').style.display='none'" style="position:absolute; top:1rem; right:1rem; background:none; border:none; color:var(--text); cursor:pointer; font-size:1.5rem;">&times;</button>
        <h2 style="font-family:'Orbitron', sans-serif; margin-bottom:1.5rem; color:var(--neon);">Saved Jobs</h2>
        <div id="saved-jobs-list" class="jobs-grid"></div>
    </div>
</div>

<!-- Job Detail Modal -->
<div id="job-detail-modal" style="display:none; position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.6); z-index:9998; backdrop-filter:blur(8px); align-items:center; justify-content:center;">
    <div style="background:var(--glass-bg); border:1px solid var(--border); border-radius:16px; padding:2rem; width:90%; max-width:800px; max-height:85vh; overflow-y:auto; position:relative; box-shadow:0 10px 40px rgba(0,0,0,0.5); color:var(--text);">
        <button onclick="document.getElementById('job-detail-modal').style.display='none'" style="position:absolute; top:1rem; right:1rem; background:none; border:none; color:var(--text); cursor:pointer; font-size:1.5rem;">&times;</button>
        <div style="display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:1rem;">
            <div>
                <h2 id="jd-title" style="font-family:'Orbitron', sans-serif; font-size:1.8rem; margin-bottom:0.5rem; color:var(--neon);">Job Title</h2>
                <h3 id="jd-company" style="font-size:1.1rem; color:var(--text-muted);">Company</h3>
            </div>
            <div id="jd-score" class="score-pill" style="font-size:1.2rem; padding:0.5rem 1rem;">95% Match</div>
        </div>
        <div class="card-tags" id="jd-tags" style="margin-bottom:1.5rem;"></div>
        
        <div style="background:rgba(0,0,0,0.2); padding:1rem; border-radius:8px; margin-bottom:1.5rem; border:1px solid rgba(255,255,255,0.05);">
            <h4 style="margin-bottom:0.8rem; color:var(--neon2);">AI Compatibility Analysis</h4>
            <div id="jd-analysis" style="display:flex; flex-wrap:wrap; gap:0.5rem;"></div>
        </div>
        
        <h4 style="margin-bottom:0.8rem; border-bottom:1px solid var(--border); padding-bottom:0.5rem;">Full Description</h4>
        <div id="jd-desc" style="line-height:1.6; white-space:pre-wrap; font-size:0.95rem; color:var(--text-muted);"></div>
        
        <div style="margin-top:2rem; text-align:right;">
            <a id="jd-apply-btn" href="#" target="_blank" style="text-decoration:none; display:inline-flex; align-items:center; gap:0.5rem; background: var(--neon); color:#000; padding:0.8rem 1.5rem; border-radius:8px; font-weight:700; font-size:1rem; transition:all 0.3s ease;">
                Apply Now <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24"><path d="M21 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h6M16 3h5v5M10 14 21 3"/></svg>
            </a>
        </div>
    </div>
</div>
"""
if "parsing-overlay" not in html:
    html = html.replace('</body>', f'{modals}\\n</body>')

# 5. Inject JS logic into script tag
js_logic = """
        /* --- SMART SKILL CHIPS LOGIC --- */
        const skillsContainer = document.getElementById('skills-chips');
        const visualInput = document.getElementById('inp-skills-visual');
        const hiddenInput = document.getElementById('inp-skills');
        let skillList = [];

        function renderChips() {
            skillsContainer.innerHTML = '';
            skillList.forEach((sk, i) => {
                const el = document.createElement('div');
                el.className = 'skill-chip-ui';
                el.innerHTML = `${sk} <span onclick="removeSkill(${i})">&times;</span>`;
                skillsContainer.appendChild(el);
            });
            hiddenInput.value = skillList.join(', ');
        }

        function removeSkill(idx) {
            skillList.splice(idx, 1);
            renderChips();
        }

        if(visualInput) {
            visualInput.addEventListener('keydown', (e) => {
                if(e.key === 'Enter' || e.key === ',') {
                    e.preventDefault();
                    const val = visualInput.value.trim().replace(/,/g, '');
                    if(val && !skillList.includes(val)) {
                        skillList.push(val);
                        renderChips();
                    }
                    visualInput.value = '';
                }
                if(e.key === 'Backspace' && visualInput.value === '' && skillList.length > 0) {
                    skillList.pop();
                    renderChips();
                }
            });
        }

        /* --- SAVED JOBS LOGIC --- */
        let savedJobs = JSON.parse(localStorage.getItem('savedJobs') || '[]');

        function toggleSave(btn, idx, isFromSavedList=false) {
            event.stopPropagation();
            let job;
            if(isFromSavedList) {
                job = savedJobs[idx];
            } else {
                job = allResults[idx];
            }
            if(!job) return;
            
            const existingIdx = savedJobs.findIndex(j => j.id === job.id);
            if(existingIdx >= 0) {
                savedJobs.splice(existingIdx, 1);
                btn.classList.remove('saved');
                btn.innerHTML = '<svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>';
            } else {
                savedJobs.push(job);
                btn.classList.add('saved');
                btn.innerHTML = '<svg width="18" height="18" fill="currentColor" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>';
            }
            localStorage.setItem('savedJobs', JSON.stringify(savedJobs));
            if(document.getElementById('saved-modal').style.display === 'flex') {
                renderSavedJobs();
            }
        }

        function openSavedJobs(e) {
            e.preventDefault();
            document.getElementById('saved-modal').style.display = 'flex';
            renderSavedJobs();
        }

        function renderSavedJobs() {
            const g = document.getElementById('saved-jobs-list');
            g.innerHTML = '';
            if(savedJobs.length === 0) {
                g.innerHTML = '<div style="color:var(--text-muted); padding:2rem; text-align:center;">No saved jobs yet.</div>';
                return;
            }
            savedJobs.forEach((j, i) => {
                const c = document.createElement('div');
                c.className = 'job-card';
                c.innerHTML = `
                    <div class="card-inner-wrap" style="position:relative;">
                        <button class="save-job-btn saved" onclick="toggleSave(this, ${i}, true)" style="position:absolute; top:1rem; right:1rem; background:none; border:none; color:var(--neon); cursor:pointer; z-index:10;">
                            <svg width="18" height="18" fill="currentColor" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>
                        </button>
                        <div class="card-company">${j.company}</div>
                        <div class="card-title">${j.title}</div>
                        <div class="card-tags" style="margin-top:1rem;">
                            <span class="tag">📍 ${j.location}</span>
                        </div>
                        <div style="margin-top:1.5rem;">
                            <a href="${j.url}" target="_blank" style="color:var(--neon2); font-weight:600; text-decoration:none;">Apply Now &rarr;</a>
                        </div>
                    </div>`;
                g.appendChild(c);
            });
        }

        /* --- LIGHT THEME TOGGLE --- */
        function toggleTheme(e) {
            e.preventDefault();
            document.body.classList.toggle('light-mode');
        }

        /* --- AI PARSER ANIMATION --- */
        async function runParsingAnimation(text) {
            const overlay = document.getElementById('parsing-overlay');
            const term = document.getElementById('parsing-term');
            overlay.style.display = 'flex';
            term.innerHTML = '';
            
            const logs = [
                "INITIALIZING NEURAL PARSER...",
                "READING DOCUMENT STREAM...",
                "EXTRACTING TEXT ENTITIES...",
                "RUNNING NLP CLASSIFICATION...",
                "MAPPING TO DOMAIN ONTOLOGIES...",
                "IDENTIFYING KEY SKILLS:"
            ];
            
            for(let lg of logs) {
                const line = document.createElement('div');
                line.textContent = `> ${lg}`;
                term.appendChild(line);
                await new Promise(r => setTimeout(r, 200 + Math.random()*200));
            }
            
            // Extract some dummy skills from text to simulate AI
            const found = text.substring(0,200).split(/\\s+/).filter(w => w.length > 4).slice(0, 5);
            for(let f of found) {
                const line = document.createElement('div');
                line.style.color = 'var(--neon2)';
                line.textContent = `   [+] Extracted: ${f}`;
                term.appendChild(line);
                await new Promise(r => setTimeout(r, 150));
            }
            
            const line = document.createElement('div');
            line.style.marginTop = "1rem";
            line.style.color = "var(--neon)";
            line.textContent = "> PARSING COMPLETE. INJECTING TO UI...";
            term.appendChild(line);
            
            await new Promise(r => setTimeout(r, 800));
            overlay.style.display = 'none';
        }

        /* --- DETAILED MODAL --- */
        function openDetailModal(idx) {
            const job = allResults[idx];
            if(!job) return;
            const m = document.getElementById('job-detail-modal');
            document.getElementById('jd-title').textContent = job.title;
            document.getElementById('jd-company').textContent = job.company;
            document.getElementById('jd-score').textContent = `Match Score: ${job.score}%`;
            document.getElementById('jd-score').className = `score-pill score-${job.score >= 90 ? 'high' : (job.score >= 70 ? 'med' : 'low')}`;
            
            document.getElementById('jd-tags').innerHTML = `
                <span class="tag">📍 ${job.location}</span>
                <span class="tag">💼 ${job.type}</span>
            `;
            
            document.getElementById('jd-desc').textContent = job.desc || 'No detailed description provided.';
            const applyBtn = document.getElementById('jd-apply-btn');
            if(job.url && job.url !== '#') {
                applyBtn.href = job.url;
                applyBtn.style.display = 'inline-flex';
            } else {
                applyBtn.style.display = 'none';
            }
            
            // Highlight skills logic
            const analysis = document.getElementById('jd-analysis');
            analysis.innerHTML = '';
            skillList.forEach(sk => {
                const isMatch = (job.desc || '').toLowerCase().includes(sk.toLowerCase()) || (job.title || '').toLowerCase().includes(sk.toLowerCase());
                const el = document.createElement('span');
                el.style.padding = '0.3rem 0.6rem';
                el.style.borderRadius = '4px';
                el.style.fontSize = '0.8rem';
                el.style.fontWeight = '600';
                if(isMatch) {
                    el.style.background = 'rgba(0, 255, 65, 0.1)';
                    el.style.color = 'var(--neon2)';
                    el.style.border = '1px solid var(--neon2)';
                    el.textContent = `✓ ${sk}`;
                } else {
                    el.style.background = 'rgba(255, 0, 0, 0.1)';
                    el.style.color = '#ef4444';
                    el.style.border = '1px solid #ef4444';
                    el.textContent = `✗ ${sk}`;
                }
                analysis.appendChild(el);
            });
            if(skillList.length === 0) {
                 analysis.innerHTML = '<span style="color:var(--text-muted); font-size:0.85rem;">No skills entered to analyze.</span>';
            }
            
            m.style.display = 'flex';
        }

"""
if "/* --- SMART SKILL CHIPS LOGIC --- */" not in html:
    html = html.replace("let selDomains = [], allResults = [], currentName = '';", "let selDomains = [], allResults = [], currentName = '';\\n" + js_logic)

# Replace handleFileUpload body
old_upload = """
                    const reader = new FileReader();
                    reader.onload = function(e) {
                        document.getElementById('inp-skills').value = e.target.result.substring(0, 500);
                    };
                    reader.readAsText(file);
"""
new_upload = """
                    const reader = new FileReader();
                    reader.onload = async function(e) {
                        const txt = e.target.result;
                        await runParsingAnimation(txt);
                        // Populate skills visual
                        const extracted = txt.substring(0, 200).split(/[\\s,]+/).filter(w => w.length > 4).slice(0, 8);
                        extracted.forEach(ex => {
                            if(!skillList.includes(ex)) skillList.push(ex);
                        });
                        renderChips();
                    };
                    reader.readAsText(file);
"""
if "runParsingAnimation(txt)" not in html:
    html = html.replace(old_upload, new_upload)

# Replace renderCards to include save button and open detail modal on click
if "save-job-btn" not in html:
    html = html.replace("""<div class="card-top">
                            <div class="rank-badge">${i + 1}</div>
                            <div class="score-pill""", 
    """<button class="save-job-btn ${savedJobs.some(x=>x.id===j.id)?'saved':''}" onclick="toggleSave(this, ${i})" style="position:absolute; top:1rem; right:1rem; background:none; border:none; color:var(--text-muted); cursor:pointer; z-index:10; transition:all 0.3s ease;">
                            ${savedJobs.some(x=>x.id===j.id) ? '<svg width="18" height="18" fill="var(--neon)" stroke="var(--neon)" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>' : '<svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"/></svg>'}
                        </button>
                        <div class="card-top">
                            <div class="rank-badge">${i + 1}</div>
                            <div class="score-pill""")

if "openDetailModal(i)" not in html:
    html = html.replace("c.addEventListener('click', () => _openFromCard(i));", "c.addEventListener('click', () => openDetailModal(i));")
    
    html = re.sub(
        r'<button class="expand-btn".*?Read More.*?</button>',
        '<button class="expand-btn" onclick="event.stopPropagation(); openDetailModal(${i})">Analyze Compatibility <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg></button>',
        html
    )

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)

# CSS Modifications
css_additions = """

/* --- Light Theme Variables --- */
body.light-mode {
    --bg-color: #f3f4f6;
    --text: #1f2937;
    --text-muted: #6b7280;
    --glass-bg: rgba(255, 255, 255, 0.7);
    --border: rgba(0, 0, 0, 0.1);
    --neon: #2563eb;
    --neon-glow: rgba(37, 99, 235, 0.2);
    --neon2: #059669;
}

body.light-mode::before {
    background: radial-gradient(circle at 50% 50%, rgba(37, 99, 235, 0.1), transparent 60%);
}
body.light-mode::after {
    opacity: 0.05;
}

body.light-mode .mac-dock {
    background: rgba(255, 255, 255, 0.5);
    border: 1px solid rgba(0,0,0,0.1);
    box-shadow: 0 10px 30px rgba(0,0,0,0.05);
}

body.light-mode .glass-input {
    background: rgba(255,255,255,0.8);
    color: #1f2937;
}

body.light-mode .domain-chip {
    background: rgba(255,255,255,0.8);
    color: #4b5563;
    border: 1px solid rgba(0,0,0,0.1);
}
body.light-mode .domain-chip.selected {
    background: var(--neon-glow);
    border-color: var(--neon);
    color: var(--neon);
}

/* --- Skills Chips UI --- */
.skills-chip-container {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
    cursor: text;
}
.skill-chip-ui {
    background: rgba(0, 255, 255, 0.1);
    border: 1px solid var(--neon);
    color: var(--neon);
    padding: 0.2rem 0.6rem;
    border-radius: 16px;
    font-size: 0.85rem;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}
.skill-chip-ui span {
    cursor: pointer;
    font-weight: bold;
}
.skill-chip-ui span:hover {
    color: #ff0000;
}

body.light-mode .skill-chip-ui {
    background: rgba(37, 99, 235, 0.1);
}

.save-job-btn:hover {
    transform: scale(1.1);
    color: var(--neon) !important;
}
.save-job-btn.saved svg {
    fill: var(--neon);
    stroke: var(--neon);
}
"""
if "/* --- Light Theme Variables --- */" not in css:
    with open(css_path, "a", encoding="utf-8") as f:
        f.write(css_additions)

print("Updated successfully")
