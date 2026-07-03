# NexusAI - AI-Based Job Recommendation System

NexusAI is a modern, high-performance web application designed to connect tech professionals with relevant career opportunities. Using a hybrid matching engine (combining TF-IDF semantic search, custom user/job profile vector space modeling, and live remote API updates), the system analyzes user skills, domains, and resumes to recommend job openings with precision.

---

## 🚀 Key Features

* **Hybrid Recommendation Engine**:
  * **Content-Based Filtering**: Transforms job postings (Title, Skills, Description) into high-dimensional TF-IDF vectors and measures semantic similarity using cosine distance.
  * **Vector Profile Matching**: Utilizes multi-dimensional profile alignment (Languages, Frameworks, Platforms, Databases, Domains) computed from preprocessed developer survey data.
* **Resume Parser & Extractor**:
  * Supports uploading resumes in **PDF** or **TXT** formats.
  * Automatically extracts core technical skills and developer domains using regex-based boundary keyword extraction.
  * Dynamically populates matching criteria on the dashboard and estimates a profile completion/sync percentage.
* **Live Integration**:
  * Integrates real-time remote developer opportunities via the **Remotive API** alongside local dataset matching.
* **User Dashboard & Analytics**:
  * Clean, interactive glassmorphic design featuring responsive tables, dynamic matching scores (%), and visual cards.
  * CSV exporter for recommendations.
  * Persisted user search history with deletion.
* **Secure Authentication**:
  * Built-in Flask authentication (Flask-Login) with hashed password storage (Werkzeug) and SQLite database persistence.

---

## 🛠️ Technology Stack

* **Backend Framework**: Flask, Python 3
* **Machine Learning & Matching**: Scikit-Learn (TF-IDF Vectorization, Cosine Similarity), Pandas, NumPy
* **Database & Persistence**: SQLAlchemy (ORM), SQLite (local development), PostgreSQL-ready
* **Text Extraction**: PyPDF2 (PDF parser), Regular Expressions (Re)
* **Frontend UI**: Vanilla CSS3 (Custom CSS Grid, Glassmorphism, animations, responsive design), HTML5, JavaScript (Fetch API for asynchronous data operations)

---

## 📂 Project Structure

```text
├── app.py                     # Main Flask application, routes, models, & matching engine
├── requirements.txt           # Python library dependencies
├── clean_notebook.py          # Jupyter notebook cleaning utility
├── apply_changes.py           # Helper script for updating schema indices
├── data/                      # Core dataset and profile mapping vectors
│   ├── dice_com-job_us_sample.csv       # Job descriptions dataset (~61 MB)
│   ├── survey_results_public.csv.zip    # Stack Overflow developer survey (Compressed, ~20 MB)
│   ├── domain_job_profile.csv           # Mapped domain profiles for jobs
│   ├── languages_profile_user.csv       # Language vector matrices for users
│   └── ...                              # Frameworks, databases, and platform mappings
├── Features/                  # Extracted profile features (CSV format)
├── static/                    # Client-side static assets
│   ├── css/main.css           # Premium dark mode & layout styles
│   └── js/main.js             # Async AJAX requests, dashboard handlers, and UI logic
├── templates/                 # Jinja2 HTML templates
│   ├── index.html             # User recommendation dashboard
│   ├── login.html             # User authentication (Login)
│   ├── register.html          # User authentication (Registration)
│   └── history.html           # Persisted user search history log
└── validation/                # ML validation models, cluster centroids, & evaluation notebooks
```

---

## ⚙️ Installation & Setup

### Prerequisites
* Python 3.8 or higher installed.
* Git installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/ullasgowda11/AI-Based-Job-Recommendation-System.git
cd AI-Based-Job-Recommendation-System
```

### 2. Set Up a Virtual Environment
```bash
# Create a virtual environment
python -m venv .venv

# Activate the virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Initialization
The application will automatically create and initialize the local SQLite database (`nexusai.db`) when launched for the first time.

### 5. Running the Application
Start the Flask development server:
```bash
python app.py
```
Open your browser and navigate to:
👉 **`http://127.0.50:5050`** (or `http://localhost:5050`)

---

## 📊 Preprocessing & Model Training Details

To understand the core feature engineering behind this recommendation model, refer to the Jupyter Notebooks located in the root and `validation/` folders:
1. **`feature_extraction_user_a.ipynb` / `feature_extraction_user_b.ipynb`**: Demonstrates preprocessing steps to map raw Stack Overflow survey data (languages worked with, databases worked with, framework preference) into binary vector columns.
2. **`Job Postings preprocessing.ipynb`**: Cleans Dice.com postings, parses unstructured job descriptions, and matches them with equivalent developer skill taxonomy.
3. **`collaborative filtering.ipynb`**: Code demonstrating collaborative filtering prototypes evaluated alongside the final Content-Based system.
