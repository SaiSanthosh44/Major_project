# Smart Hiring: Automate, Analyze, and Select the Best Talent

An AI-powered recruitment automation platform built with Django that streamlines the hiring process through intelligent resume screening, candidate matching, and interview management.

## 📋 Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage Guide](#usage-guide)
- [How It Works](#how-it-works)
- [Database Models](#database-models)
- [API Endpoints](#api-endpoints)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Overview

Smart Hiring is an intelligent recruitment management system that uses AI/ML algorithms to:
- Automatically match candidate resumes with job descriptions
- Calculate compatibility scores using semantic similarity
- Generate personalized interview questions
- Automate interview scheduling and email notifications
- Provide an ATS (Applicant Tracking System) for both candidates and HR

---

## ✨ Key Features

### 🔐 Multi-Role User Management
- **Admin (Superuser)**: Full system control, user approval/management
- **HR (Staff Users)**: Post jobs, screen candidates, schedule interviews
- **Candidates**: Create resumes, test against job descriptions

### 🤖 AI-Powered Matching
- **Keyword Extraction**: Uses KeyBERT to extract relevant terms from resumes and job descriptions
- **Semantic Similarity**: Uses SBERT (Sentence Transformers) to calculate match scores
- **Smart Ranking**: Automatically ranks candidates by compatibility score

### 📊 ATS (Applicant Tracking System)
- **Candidate ATS**: Users can test their resume against any job description
- **HR ATS**: HR can post job descriptions and see ranked candidate matches
- **Match Analysis**: Shows matched and unmatched keywords

### 📅 Interview Management
- **Shortlist Candidates**: HR can shortlist candidates from match results
- **Schedule Interviews**: Set date and time for interviews
- **Automated Emails**: Sends interview details to candidates via email
- **Question Generation**: AI generates 30+ domain-specific interview questions based on:
  - Job description keywords
  - Candidate skills and experience
  - Wikipedia context for technical topics

### 📧 Email Automation
- Automated interview scheduling notifications
- Uses Yagmail for Gmail integration

---

## 🛠 Technology Stack

### Backend
- **Django 5.0.7**: Web framework
- **Python 3.11.7**: Programming language
- **SQLite3**: Database

### AI/ML Libraries
- **KeyBERT 0.9.0**: Keyword extraction
- **Sentence Transformers 3.4.1**: Semantic similarity (SBERT)
- **PyTorch 2.0.1**: Deep learning backend
- **Scikit-learn 1.3.2**: ML utilities
- **Spacy** (optional): NLP processing

### Frontend
- **Bootstrap 5**: Responsive UI framework
- **JavaScript**: Dynamic interactions
- **HTML5/CSS3**: Structure and styling

### Other Tools
- **Yagmail**: Gmail automation
- **Wikipedia API**: Fetching technical context
- **Django REST Framework**: API endpoints

---

## 📁 Project Structure

```
App/
├── Backend/                    # Main Django project
│   ├── settings.py            # Project settings
│   ├── urls.py                # URL routing
│   ├── views.py               # Authentication views
│   └── wsgi.py                # WSGI configuration
│
├── Admins/                    # Admin management app
│   ├── models.py              # (Empty - uses Django's User model)
│   ├── views.py               # Admin dashboard, user management
│   └── urls.py                # Admin routes
│
├── humanresourse/             # HR management app
│   ├── models.py              # (Empty - uses Users models)
│   ├── views.py               # HR ATS, interview scheduling
│   └── urls.py                # HR routes
│
├── Users/                     # Candidate management app
│   ├── models.py              # Resume, Skill, Experience, Education, etc.
│   ├── views.py               # User ATS, resume management
│   └── urls.py                # User routes
│   └── migrations/            # Database migrations
│
├── templates/                 # HTML templates
│   ├── admin/                 # Admin templates
│   ├── hr/                    # HR templates
│   ├── user/                  # User templates
│   └── index.html             # Landing/login page
│
├── static/                    # Static files
│   └── assets/                # CSS, JS, images
│
├── db.sqlite3                 # SQLite database
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

---

## 🚀 Installation

### Prerequisites
- Python 3.11.7 or higher
- Anaconda/Miniconda (recommended) or pip
- Git (optional)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd "Smart Hiring Automate, Analyze, and Select the Best Talent/App"
```

### Step 2: Create Virtual Environment
```bash
# Using Conda (recommended)
conda create -n smart_hiring python=3.11.7
conda activate smart_hiring

# OR using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note**: The `requirements.txt` contains many packages. For minimal installation, you only need:
```bash
pip install Django==5.0.7 keybert==0.9.0 sentence-transformers==3.4.1 torch==2.0.1 scikit-learn==1.3.2 yagmail wikipediaapi
```

### Step 4: Apply Database Migrations
```bash
python manage.py migrate
```

### Step 5: Create Superuser (Admin)
```bash
python manage.py createsuperuser
# Follow prompts to create admin credentials
```

### Step 6: Run Development Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

---

## ⚙️ Configuration

### Email Configuration (Optional)
To enable automated interview emails, update `humanresourse/views.py`:

```python
EMAIL_USER = 'your-email@gmail.com'
EMAIL_APP_PASSWORD = 'your-app-password'
password is hbjkjqkgkdcldkks
```

**To get Gmail App Password:**
1. Enable 2-Factor Authentication on your Google account
2. Go to: https://myaccount.google.com/apppasswords
3. Generate an app password for "Mail"
4. Use this 16-character password in the code

### Security Settings (Production)
Before deploying to production, update `Backend/settings.py`:

```python
DEBUG = False
SECRET_KEY = 'generate-new-secret-key'
ALLOWED_HOSTS = ['yourdomain.com']
```

---

## 📖 Usage Guide

### For Admin

1. **Login**: Use superuser credentials at `http://127.0.0.1:8000/`
2. **Manage Users**: Navigate to "Users" to approve/deactivate regular users
3. **Manage HR**: Navigate to "Hrs" to approve/deactivate HR users

### For Candidates

1. **Register**: Click "Register" on the homepage
2. **Wait for Approval**: Admin must activate your account
3. **Login**: Use your credentials
4. **Create Resume**: 
   - Go to "Resume" section
   - Fill in personal details, skills, experience, education, certificates
5. **Test ATS**:
   - Go to "ATS" section
   - Paste a job description
   - Get match score and keyword analysis

### For HR

1. **Register as HR**: Check "Register as HR" during registration
2. **Wait for Approval**: Admin must activate your HR account
3. **Login**: Use your credentials
4. **Post Job & Screen**:
   - Go to "ATS" section
   - Enter job description
   - View ranked candidates with match scores
   - Shortlist candidates
5. **Schedule Interviews**:
   - Go to "Shortlisted Candidates"
   - Click "Schedule Interview"
   - Select date and time
   - Automated email sent to candidate
6. **View Interviews**:
   - Go to "Interviews" section
   - Generate AI-powered interview questions

---

## 🔄 How It Works

### 1. User Registration & Approval Flow
```
User Registers → Admin Receives Request → Admin Approves → User Can Login
```

### 2. Resume Matching Algorithm

**Step 1: Keyword Extraction**
```python
# Uses KeyBERT to extract important keywords
job_keywords = ["Python", "Django", "machine learning", "data engineering"]
resume_keywords = ["Python", "Django", "Flask", "data analysis"]
```

**Step 2: Semantic Encoding**
```python
# Converts text to numerical vectors using SBERT
job_embedding = bert_model.encode(job_description)
resume_embedding = bert_model.encode(resume_text)
```

**Step 3: Similarity Calculation**
```python
# Calculates cosine similarity
score = cosine_similarity(job_embedding, resume_embedding) * 100
# Returns: 75.5% match
```

**Step 4: Ranking**
```
Candidates sorted by score (highest to lowest)
```

### 3. Interview Question Generation

**Process:**
1. Extract keywords from job description using KeyBERT
2. Fetch Wikipedia context for technical terms
3. Generate questions based on:
   - Candidate's skills
   - Work experience
   - Job requirements
4. Shuffle and return 30 unique questions

**Example Questions:**
```
- "Can you explain Python in detail?"
- "How have you applied Django in your past projects?"
- "Tell me about your role at [Company Name]."
- "How does machine learning impact this industry?"
```

---

## 🗄 Database Models

### Resume
```python
- user (OneToOne with User)
- name, email, contact, address
```

### Skill
```python
- resume (ForeignKey)
- name
```

### Experience
```python
- resume (ForeignKey)
- company, position, duration
```

### Education
```python
- resume (ForeignKey)
- institution, degree, year
```

### Certificate
```python
- resume (ForeignKey)
- name, issued_by
```

### ShortlistedCandidate
```python
- job_description (TextField)
- name, email, contact
- shortlisted_at (DateTime)
```

### ScheduledInterview
```python
- candidate (ForeignKey to ShortlistedCandidate)
- interview_date, interview_time
- created_at (DateTime)
```

---

## 🌐 API Endpoints

### Authentication
```
GET  /                          # Landing page
POST /user_login/               # User login
POST /user_registration/        # User registration
GET  /user_logout/              # Logout
```

### Admin Routes
```
GET  /Admins/adminhome/                          # Manage users
POST /Admins/admin_update_userstatus/<user_id>/  # Toggle user status
GET  /Admins/adminhrhome/                        # Manage HR users
POST /Admins/admin_update_hrstatus/<user_id>/    # Toggle HR status
```

### User Routes
```
GET  /Users/userhome/           # User dashboard
GET  /Users/resume/             # View/edit resume
POST /Users/resume/             # Save resume
GET  /Users/user_Ats/           # ATS page
POST /Users/user_Ats/           # Calculate match score
```

### HR Routes
```
GET  /humanresourse/hrhome/                      # HR dashboard
GET  /humanresourse/hr_jd/                       # Post job description
POST /humanresourse/hr_jd/                       # Screen candidates
POST /humanresourse/shortlist_candidate/         # Shortlist candidate
GET  /humanresourse/shortlisted_candidates/      # View shortlisted
POST /humanresourse/schedule_interview/          # Schedule interview
GET  /humanresourse/scheduled-interviews/        # View interviews
GET  /humanresourse/interview_questions/<id>/    # Generate questions
POST /humanresourse/delete_candidate/<id>/       # Delete candidate
```

---

## 🐛 Troubleshooting

### Issue 1: CSRF Token Error
**Error**: `Forbidden (CSRF token from POST incorrect.)`

**Solution**:
- Hard refresh page: `Ctrl + F5`
- Clear browser cache/cookies
- Use incognito window
- Always refresh after server restart

### Issue 2: AI Models Not Loading
**Error**: `'NoneType' object has no attribute 'extract_keywords'`

**Solution**:
- Ensure models are initialized in views:
  ```python
  kw_model = KeyBERT()
  bert_model = SentenceTransformer("all-MiniLM-L6-v2")
  ```
- Check if required packages are installed
- Restart Django server

### Issue 3: Email Not Sending
**Error**: Authentication failure or email not delivered

**Solution**:
- Enable 2FA on Gmail
- Generate app password
- Update email credentials in code
- Check internet connection

### Issue 4: Template Not Found
**Error**: `TemplateDoesNotExist at /path/`

**Solution**:
- Check template path case sensitivity (Admin vs admin)
- Verify `TEMPLATES['DIRS']` in settings.py
- Ensure template files exist in correct folders

### Issue 5: Database Errors
**Error**: `no such table` or migration issues

**Solution**:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue 6: Static Files Not Loading
**Error**: CSS/JS not working

**Solution**:
```bash
python manage.py collectstatic
```
Or check `STATICFILES_DIRS` in settings.py

---

## 🔒 Security Notes

⚠️ **Before Production Deployment:**

1. **Change SECRET_KEY**: Generate a new secret key
2. **Set DEBUG = False**: Never run production with DEBUG=True
3. **Configure ALLOWED_HOSTS**: Add your domain
4. **Remove Hardcoded Credentials**: Use environment variables
5. **Use HTTPS**: Enable SSL/TLS
6. **Database**: Switch from SQLite to PostgreSQL/MySQL
7. **Add Rate Limiting**: Prevent abuse
8. **Enable CSRF Protection**: Already enabled, don't disable

---

## 📝 License

This project is for educational/commercial use. Please add appropriate license information.

---

## 👥 Contributors

- Project Developer: [Your Name]
- Email: [Contact Email]

---

## 🎓 Acknowledgments

- Django Framework
- KeyBERT for keyword extraction
- Sentence Transformers for semantic similarity
- Bootstrap for UI components
- Wikipedia API for technical context

---

## 📞 Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Contact: [your-email@example.com]

---

**Last Updated**: February 2026

**Version**: 1.0.0
