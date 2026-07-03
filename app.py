from flask import Flask, request, jsonify, render_template, send_file, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity as sk_cos
import warnings, os, io, csv, time, json, requests, re, html, urllib.parse
from datetime import datetime, timezone

# Filter warnings for a cleaner console
warnings.filterwarnings('ignore')

def clean_html(raw_html):
    if not raw_html or str(raw_html).lower() == 'nan':
        return "", ""
    # Strip HTML tags
    clean = re.sub(r'<.*?>', '', str(raw_html))
    # Decode HTML entities
    clean = html.unescape(clean)
    # Extract first URL found in text as a potential direct apply link
    urls = re.findall(r'https?://[^\s<>"]+|www\.[^\s<>"]+', clean)
    direct_url = urls[0] if urls else ""
    return clean.strip(), direct_url


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "nexusai-secure-development-key-2024")

# Template filter for JSON parsing
@app.template_filter('fromjson')
def fromjson_filter(s):
    try:
        return json.loads(s) if s else []
    except:
        return []

BASE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE, "data")

# ── Database setup ─────────────────────────────────────────────────────────────
db_url = os.environ.get("DATABASE_URL")
if db_url and db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_DATABASE_URI'] = db_url or f"sqlite:///{os.path.join(BASE, 'nexusai.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login_page'
login_manager.login_message = '' 

class User(UserMixin, db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(100), nullable=False)
    email    = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)
    created  = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    searches = db.relationship('SearchHistory', backref='user', lazy=True, cascade='all,delete')

class SearchHistory(db.Model):
    id        = db.Column(db.Integer, primary_key=True)
    user_id   = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    skills    = db.Column(db.String(500))
    domains   = db.Column(db.String(500))
    results   = db.Column(db.Text)  # JSON String
    timestamp = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

@login_manager.user_loader
def load_user(uid):
    return db.session.get(User, int(uid))

# ── Constants ──────────────────────────────────────────────────────────────────
DOMAINS = [
    "Back End","C-suite executive","Cloud Computing","Data Scientist",
    "Data or business analyst","Database Administrator(DBA)","Designer",
    "DevOps","Educator or academic researcher",
    "Embedded applications or devices developer","Engineering manager",
    "Enterprise application","Front End","Full stack","Game developer",
    "Information Security","Mobile Developer","Network Engineer",
    "Product Manager","QA/Test Developer","Sales professional",
    "Software Developer/Java Developer","Student","System Administrator",
    "Web Developer",
    "Frontend Developer", "Backend Developer", "Full Stack Developer", "Mobile App Developer", "DevOps Engineer", "Cloud Engineer", "QA/Test Engineer", "System Administrator", "Data Analyst", "Data Scientist", "Machine Learning Engineer", "AI Engineer", "Data Engineer", "Business Intelligence Analyst", "UI/UX Designer", "Graphic Designer", "Product Designer", "Motion Designer", "Video Editor", "Illustrator", "Digital Marketing Specialist", "SEO Specialist", "Social Media Manager", "Content Writer / Copywriter", "Sales Executive", "Brand Manager"
]

# ── Pre-load job data ──────────────────────────────────────────────────────────
print("Initializing AI Matching Engines...")
t0 = time.time()

def load_data():
    try:
        jobs_path = os.path.join(DATA_DIR, "dice_com-job_us_sample.csv")
        df = pd.read_csv(jobs_path)
        df["skills"]         = df["skills"].fillna("")
        df["jobdescription"] = df["jobdescription"].fillna("")
        df["combined_text"]  = df["jobtitle"] + " " + df["skills"] + " " + df["jobdescription"]
        return df
    except Exception as e:
        print(f"Failed to load jobs dataset: {e}")
        return pd.DataFrame(columns=["uniq_id", "jobtitle", "company", "skills", "jobdescription"])

DF_JOBS = load_data()
TFIDF   = TfidfVectorizer(max_features=5000, stop_words="english")

if not DF_JOBS.empty:
    JOB_MAT = TFIDF.fit_transform(DF_JOBS["combined_text"])
else:
    JOB_MAT = None

def load_profile(filename, idx_col):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        print(f"Profile data missing: {filename}")
        return pd.DataFrame(), [], []
    df = pd.read_csv(path, index_col=idx_col)
    return df.fillna(0), df.columns.tolist(), df.index.tolist()

JOB_DOM_DF, JOB_DOM_COLS, JOB_IDS = load_profile("domain_job_profile.csv",    "uniq_id")
JOB_LAN_DF, _, _       = load_profile("languages_profile_job.csv", "uniq_id")
JOB_FRM_DF, _, _       = load_profile("frameworks_profile_job.csv","uniq_id")
JOB_PLT_DF, _, _       = load_profile("platforms_profile_job.csv", "uniq_id")
JOB_DBS_DF, _, _       = load_profile("databases_profile_job.csv", "uniq_id")

def norm_rows(df):
    if df.empty: return np.array([])
    m = df.values.astype(np.float32)
    n = np.linalg.norm(m, axis=1, keepdims=True); n[n==0]=1; return m/n

JOB_DOM_N = norm_rows(JOB_DOM_DF)
JOB_LAN_N = norm_rows(JOB_LAN_DF)
JOB_FRM_N = norm_rows(JOB_FRM_DF)
JOB_PLT_N = norm_rows(JOB_PLT_DF)
JOB_DBS_N = norm_rows(JOB_DBS_DF)

USR_DOM_DF, USR_DOM_COLS, _ = load_profile("domain_user_profile.csv",    "Respondent")
USR_LAN_DF, USR_LAN_COLS, _ = load_profile("languages_profile_user.csv", "Respondent")
USR_FRM_DF, USR_FRM_COLS, _ = load_profile("frameworks_profile_user.csv","Respondent")
USR_PLT_DF, USR_PLT_COLS, _ = load_profile("platforms_profile_user.csv", "Respondent")
USR_DBS_DF, USR_DBS_COLS, _  = load_profile("databases_profile_user.csv", "Respondent")

# Optimize lookup
JOB_LOOKUP = DF_JOBS.set_index("uniq_id").to_dict('index')
JOB_ID_TO_IDX = {uid: i for i, uid in enumerate(DF_JOBS["uniq_id"].tolist())}

print(f"Engines Ready ({time.time()-t0:.1f}s)")

def build_user_vec(skills, domains):
    def vec(cols, keys):
        v = np.zeros(len(cols), dtype=np.float32)
        cm = {c.lower(): i for i, c in enumerate(cols)}
        for k in keys:
            kl = k.lower()
            if kl in cm: v[cm[kl]] = 1.0
        return v
    
    # Skills match against lowercase columns in LAN/FRM/PLT/DBS
    # Domains match against exact case in DOMAINS list / USR_DOM_COLS
    return (vec(USR_DOM_COLS, domains), 
            vec(USR_LAN_COLS, skills),
            vec(USR_FRM_COLS, skills), 
            vec(USR_PLT_COLS, skills), 
            vec(USR_DBS_COLS, skills))

def nv(v):
    n = np.linalg.norm(v); return v/n if n > 0 else v

def get_dice_recommendations(skills, domains_input, top_n=15):
    if JOB_DOM_N.size == 0 or JOB_MAT is None: return []
    
    u_dom, u_lan, u_frm, u_plt, u_dbs = map(nv, build_user_vec(skills, domains_input))
    
    # Profile matching scores
    profile_scores = (0.5 * (JOB_DOM_N @ u_dom) + 
                      0.2 * (JOB_LAN_N @ u_lan) +
                      0.1 * (JOB_FRM_N @ u_frm) + 
                      0.1 * (JOB_PLT_N @ u_plt) + 
                      0.1 * (JOB_DBS_N @ u_dbs))
    
    # TF-IDF semantic scores
    qvec = TFIDF.transform([" ".join(skills + domains_input)])
    tfidf_s = sk_cos(qvec, JOB_MAT).flatten()
    
    # Align TF-IDF scores with profile IDs
    tfidf_al = np.zeros(len(JOB_IDS), dtype=np.float32)
    for i, uid in enumerate(JOB_IDS):
        idx = JOB_ID_TO_IDX.get(uid)
        if idx is not None: tfidf_al[i] = tfidf_s[idx]
    
    final = 0.7 * profile_scores + 0.3 * tfidf_al
    top_idx = np.argpartition(final, -top_n)[-top_n:]
    top_idx = top_idx[np.argsort(final[top_idx])[::-1]]
    
    results = []
    for i in top_idx:
        uid = JOB_IDS[i]
        score = float(final[i])
        r = JOB_LOOKUP.get(uid)
        if not r: continue
        
        loc = str(r.get("joblocation_address", "N/A"))
        clean_desc, direct_url = clean_html(r.get("jobdescription", ""))
        
        # Use direct URL from description if found, otherwise use aggregator URL
        final_url = direct_url if direct_url else str(r.get("advertiserurl", "#")).strip()
        final_url = urllib.parse.unquote(final_url) # Fix double encoding
        
        results.append({
            "title":    str(r.get("jobtitle", "N/A")),
            "company":  str(r.get("company", "N/A")),
            "location": loc,
            "state":    loc.split(",")[-1].strip() if "," in loc else loc,
            "type":     str(r.get("employmenttype_jobstatus", "N/A")),
            "skills":   str(r.get("skills", "N/A")),
            "desc":     clean_desc[:300] + "...",
            "url":      final_url,
            "score":    round(score * 100, 1),
            "source":   "Dice.com",
            "id":       uid
        })
    return results

def get_remotive_jobs(skills, domains_input, limit=8):
    query_parts = domains_input[:2] + skills[:2]
    query = " ".join(query_parts)
    try:
        resp = requests.get("https://remotive.com/api/remote-jobs", params={"search": query, "limit": 20}, timeout=5)
        jobs = resp.json().get("jobs", [])
    except:
        return []
    
    results = []
    for j in jobs[:limit]:
        clean_desc, _ = clean_html(j.get("description", ""))
        results.append({
            "title":    j.get("title","N/A"),
            "company":  j.get("company_name","N/A"),
            "location": j.get("candidate_required_location","Remote"),
            "state":    "Remote",
            "type":     j.get("job_type","Full Time").replace("-"," ").title(),
            "skills":   ", ".join(j.get("tags",[])),
            "desc":     clean_desc[:300] + "...",
            "url":      j.get("url","#"),
            "score":    78.0 + (len(j.get("tags", [])) * 0.5),
            "source":   "Remotive (Live)",
            "id":       str(j.get("id",""))
        })
    return results

def get_recommendations(name, skills_raw, domains_input):
    skills = [s.lower().strip() for s in skills_raw.split(",") if s.strip()]
    dice = get_dice_recommendations(skills, domains_input)
    remotive = get_remotive_jobs(skills, domains_input)
    all_jobs = dice + remotive
    all_jobs.sort(key=lambda x: x.get("score", 0), reverse=True)
    return all_jobs[:10]

# ── Routes ─────────────────────────────────────────────────────────────────────
@app.route("/")
@login_required
def index():
    return render_template("index.html", user=current_user)

@app.route("/login", methods=["GET","POST"])
def login_page():
    if request.method == "POST":
        data = request.json
        user = User.query.filter_by(email=data.get("email")).first()
        if user and check_password_hash(user.password, data.get("password")):
            login_user(user, remember=True)
            return jsonify({"ok": True, "name": user.name})
        return jsonify({"error": "Invalid email or password"}), 401
    return render_template("login.html")

@app.route("/register", methods=["GET","POST"])
def register_page():
    if request.method == "POST":
        data = request.json
        if not data.get("email") or not data.get("password"):
            return jsonify({"error": "Missing email or password"}), 400
        if User.query.filter_by(email=data["email"]).first():
            return jsonify({"error": "Email already registered"}), 400
        user = User(name=data.get("name", "User"), email=data["email"],
                    password=generate_password_hash(data["password"]))
        db.session.add(user); db.session.commit()
        login_user(user, remember=True)
        return jsonify({"ok": True, "name": user.name})
    return render_template("register.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login_page"))

@app.route("/history")
@login_required
def history_page():
    searches = SearchHistory.query.filter_by(user_id=current_user.id)\
                                  .order_by(SearchHistory.timestamp.desc()).all()
    return render_template("history.html", searches=searches, user=current_user)

@app.route("/api/history/<int:hid>", methods=["DELETE"])
@login_required
def delete_history(hid):
    h = SearchHistory.query.filter_by(id=hid, user_id=current_user.id).first()
    if h:
        db.session.delete(h); db.session.commit()
        return jsonify({"ok": True})
    return jsonify({"error": "Not found"}), 404

@app.route("/api/domains")
def get_domains():
    return jsonify(DOMAINS)

@app.route("/api/me")
def get_me():
    if current_user.is_authenticated:
        return jsonify({"loggedIn": True, "name": current_user.name, "email": current_user.email})
    return jsonify({"loggedIn": False})

@app.route("/api/recommend", methods=["POST"])
def recommend():
    data    = request.json
    name    = data.get("name", "User")
    skills  = data.get("skills", "")
    domains = data.get("domains", [])
    if not domains:
        return jsonify({"error": "Please select at least one domain."}), 400
    try:
        results = get_recommendations(name, skills, domains)
        if current_user.is_authenticated:
            h = SearchHistory(user_id=current_user.id,
                              skills=skills, domains=",".join(domains),
                              results=json.dumps(results[:10]))
            db.session.add(h); db.session.commit()
        return jsonify({"name": name, "results": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/export", methods=["POST"])
def export_csv():
    data = request.json; jobs = data.get("results", [])
    si = io.StringIO()
    w = csv.DictWriter(si, fieldnames=["title", "company", "location", "type", "score", "source", "url", "skills"])
    w.writeheader()
    for j in jobs: 
        w.writerow({k: j.get(k, "") for k in ["title", "company", "location", "type", "score", "source", "url", "skills"]})
    out = io.BytesIO(si.getvalue().encode()); out.seek(0)
    return send_file(out, mimetype="text/csv", as_attachment=True,
                     download_name=f"{data.get('name', 'jobs')}_recommendations.csv")

@app.route("/api/upload-resume", methods=["POST"])
def upload_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400
        
    text = ""
    filename = file.filename.lower()
    if filename.endswith(".txt"):
        text = file.read().decode("utf-8", errors="ignore")
    elif filename.endswith(".pdf"):
        try:
            import pypdf
            reader = pypdf.PdfReader(file)
            text_parts = []
            for page in reader.pages:
                t = page.extract_text()
                if t: text_parts.append(t)
            text = " ".join(text_parts)
        except Exception as e:
            file.seek(0)
            text = file.read().decode("utf-8", errors="ignore")
    else:
        text = file.read().decode("utf-8", errors="ignore")
        
    found_skills = []
    found_domains = []
    
    # Pre-compiled list of skills from user profile columns
    all_keywords = []
    all_keywords.extend(USR_LAN_COLS)
    all_keywords.extend(USR_FRM_COLS)
    all_keywords.extend(USR_PLT_COLS)
    all_keywords.extend(USR_DBS_COLS)
    
    text_lower = text.lower()
    
    for kw in all_keywords:
        kw_clean = kw.strip()
        if not kw_clean or len(kw_clean) < 2: continue
        # Precise word boundaries
        pattern = r'\b' + re.escape(kw_clean.lower()) + r'\b'
        if re.search(pattern, text_lower):
            if kw_clean not in found_skills:
                found_skills.append(kw_clean)
                
    for dom in DOMAINS:
        dom_clean = dom.strip()
        if not dom_clean: continue
        pattern = r'\b' + re.escape(dom_clean.lower()) + r'\b'
        if re.search(pattern, text_lower):
            if dom_clean not in found_domains:
                found_domains.append(dom_clean)
                
    if not found_domains:
        found_domains = ["Software Developer/Java Developer"]
        
    sync_percent = min(30 + len(found_skills) * 8, 100)
    
    return jsonify({
        "skills": ", ".join(found_skills),
        "domains": found_domains,
        "sync_percent": sync_percent
    })

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5050, threaded=True)
