from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Resume, Skill, Experience, Certificate, Education
from django.contrib import messages
import spacy
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Resume, Skill, Experience, Education
from sentence_transformers import SentenceTransformer, util
from keybert import KeyBERT


# Load NLP Models
# nlp = spacy.load("en_core_web_sm")  # Named Entity Recognition (NER) - not needed for now

# Initialize AI models for ATS functionality
kw_model = KeyBERT()
bert_model = SentenceTransformer("all-MiniLM-L6-v2")

# Create your views here.
def userhome(request):
    user = request.user
    return render(request, 'user/userhome.html', {'user':user})

@login_required
def resume_view(request):
    # Check if user already has a resume
    resume, created = Resume.objects.get_or_create(user=request.user)

    if request.method == "POST":
        # Updating the resume details
        resume.name = request.POST.get("name")
        resume.email = request.POST.get("email")
        resume.contact = request.POST.get("contact")
        resume.address = request.POST.get("address")
        resume.save()

        # Handling Skills
        skills = request.POST.getlist("skills[]")
        Skill.objects.filter(resume=resume).delete()  # Clear existing skills
        for skill in skills:
            if skill.strip():
                Skill.objects.create(resume=resume, name=skill)

        # Handling Experiences
        companies = request.POST.getlist("company[]")
        positions = request.POST.getlist("position[]")
        durations = request.POST.getlist("duration[]")
        Experience.objects.filter(resume=resume).delete()
        for i in range(len(companies)):
            if companies[i].strip():
                Experience.objects.create(resume=resume, company=companies[i], position=positions[i], duration=durations[i])

        # Handling Certificates
        certificate_names = request.POST.getlist("certificate_name[]")
        issued_by_list = request.POST.getlist("issued_by[]")
        Certificate.objects.filter(resume=resume).delete()
        for i in range(len(certificate_names)):
            if certificate_names[i].strip():
                Certificate.objects.create(resume=resume, name=certificate_names[i], issued_by=issued_by_list[i])

        # Handling Education
        institutions = request.POST.getlist("institution[]")
        degrees = request.POST.getlist("degree[]")
        years = request.POST.getlist("year[]")
        Education.objects.filter(resume=resume).delete()
        for i in range(len(institutions)):
            if institutions[i].strip():
                Education.objects.create(resume=resume, institution=institutions[i], degree=degrees[i], year=years[i])

        return redirect("resume")

    return render(request, "user/resume.html", {"resume": resume})

def extract_keywords(text, num_keywords=10):
    """
    Extracts keywords from the given text using KeyBERT.
    """
    keywords = kw_model.extract_keywords(text, keyphrase_ngram_range=(1,2), stop_words="english", top_n=num_keywords)
    return " ".join([word[0] for word in keywords])  # Return extracted keywords as a string

def get_resume_text(resume):
    """
    Combines resume details into a single string for processing.
    """
    skills = " ".join([skill.name for skill in Skill.objects.filter(resume=resume)])
    experiences = " ".join([f"{exp.position} {exp.company}" for exp in Experience.objects.filter(resume=resume)])
    education = " ".join([f"{edu.degree} {edu.institution}" for edu in Education.objects.filter(resume=resume)])

    return f"{resume.name} {resume.email} {resume.contact} {resume.address} {skills} {experiences} {education}"

def calculate_match_score(jd_keywords, resume_keywords):
    """
    Calculates similarity score between job description and resume keywords using SBERT.
    """
    jd_embedding = bert_model.encode(jd_keywords, convert_to_tensor=True)
    resume_embedding = bert_model.encode(resume_keywords, convert_to_tensor=True)
    score = util.pytorch_cos_sim(jd_embedding, resume_embedding).item() * 100  # Convert to percentage
    return round(score, 2)

@login_required
def user_Ats(request):
    """
    Handles Job Description input, extracts keywords, compares with Resume, and calculates a match score.
    Also finds matched and unmatched keywords.
    """
    score = None
    error = None
    matched_keywords = []
    unmatched_keywords = []

    if request.method == "POST":
        job_description = request.POST.get("job_description")

        if not job_description.strip():
            error = "Please enter a valid job description!"
        else:
            try:
                # Fetch user's resume from DB
                resume = Resume.objects.get(user=request.user)
                resume_text = get_resume_text(resume)

                # Extract keywords
                jd_keywords = extract_keywords(job_description).split()  # Convert string back to list
                resume_keywords = extract_keywords(resume_text).split()

                # Compute match score
                score = calculate_match_score(" ".join(jd_keywords), " ".join(resume_keywords))

                # Identify matched and unmatched keywords
                matched_keywords = [word for word in jd_keywords if word in resume_keywords]
                unmatched_keywords = [word for word in jd_keywords if word not in resume_keywords]

            except Resume.DoesNotExist:
                error = "Resume not found. Please create your resume first."

    return render(request, "user/userats.html", {
        "score": score,
        "error": error,
        "matched_keywords": matched_keywords,
        "unmatched_keywords": unmatched_keywords
    })

