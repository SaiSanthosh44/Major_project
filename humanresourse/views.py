from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from Users.models import Resume, Skill, Experience, Education, ShortlistedCandidate, ScheduledInterview
from sentence_transformers import util
from keybert import KeyBERT
from sentence_transformers import SentenceTransformer
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import yagmail
import random
import wikipediaapi

# Initialize models
kw_model = KeyBERT()
bert_model = SentenceTransformer("all-MiniLM-L6-v2")

# Wikipedia API Setup
# wiki_api = wikipediaapi.Wikipedia("en")
wiki_api = wikipediaapi.Wikipedia(
    language="en", 
    user_agent="saisanthosh4488@gmail.com"
)

# Email credentials (Google App Password)
EMAIL_USER = 'saisanthosh4488@gmail.com'
EMAIL_APP_PASSWORD = 'hbjkjqkgkdcldkks'

# Create your views here.
def hrhome(request):
    user = request.user
    return render(request, 'hr/hrhome.html', {'user':user})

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
def hr_jd(request):
    candidates = []  # List to store candidate details and scores
    error = None
    
    if request.method == "POST":
        job_description = request.POST.get("job_description")

        if not job_description.strip():
            error = "Please enter a valid job description!"
        else:
            try:
                # Store job description in session
                request.session["job_description"] = job_description

                # Extract JD keywords
                jd_keywords = extract_keywords(job_description).split()

                # Fetch only users who have uploaded a resume
                resumes = Resume.objects.all()
                
                for resume in resumes:
                    resume_text = get_resume_text(resume).strip()
                    
                    # Skip if resume has no meaningful data
                    if not resume_text:
                        continue
                    
                    resume_keywords = extract_keywords(resume_text).split()
                    
                    # Compute match score
                    score = calculate_match_score(" ".join(jd_keywords), " ".join(resume_keywords))
                    
                    # Store candidate details
                    candidates.append({
                        "name": resume.name,
                        "email": resume.email,
                        "score": score
                    })

                # Sort candidates by highest score
                candidates = sorted(candidates, key=lambda x: x["score"], reverse=True)
            
            except Exception as e:
                error = f"An error occurred: {str(e)}"

    return render(request, "hr/hr_jd.html", {
        "candidates": candidates,
        "error": error
    })


@login_required
def shortlist_candidate(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        score = request.POST.get("score")
        
        try:
            # Fetch contact from Resume model
            resume = Resume.objects.get(email=email)
            contact = resume.contact
        except Resume.DoesNotExist:
            contact = "Not Provided"

        # Retrieve job description from session
        job_description = request.session.get("job_description", "Not Available")

        # Save shortlisted candidate
        ShortlistedCandidate.objects.create(
            job_description=job_description,
            name=name,
            email=email,
            contact=contact
        )
        
        return redirect("hr_jd")  # Redirect back to HR JD page
    
    return redirect("hr_jd")

@login_required
def shortlisted_candidates(request):
    candidates = ShortlistedCandidate.objects.all()
    return render(request, "hr/shortlisted_candidates.html", {"candidates": candidates})

@login_required
def schedule_interview(request):
    if request.method == "POST":
        candidate_id = request.POST.get("candidate_id")
        interview_date = request.POST.get("interview_date")
        interview_time = request.POST.get("interview_time")

        try:
            candidate = ShortlistedCandidate.objects.get(id=candidate_id)

            # Create Scheduled Interview
            ScheduledInterview.objects.create(
                candidate=candidate,
                interview_date=interview_date,
                interview_time=interview_time
            )

            # Email Subject & Content
            subject = "Interview Scheduled - Important Details"
            message = f"""
            Dear {candidate.name},

            Your interview has been scheduled.

            📌 **Date:** {interview_date}  
            🕒 **Time:** {interview_time}  
            🏢 **Job Description:** {candidate.job_description}  

            Please be available at the scheduled time. If you have any questions, feel free to reach out.

            Best regards,  
            HR Team
            """

            # Sending Email using yagmail
            yag = yagmail.SMTP(EMAIL_USER, EMAIL_APP_PASSWORD)
            yag.send(to=candidate.email, subject=subject, contents=message)

            # Success Message
            messages.success(request, f"Interview Scheduled & Email Sent to {candidate.email}!")

        except ShortlistedCandidate.DoesNotExist:
            messages.error(request, "Candidate Not Found!")

    return redirect("shortlisted_candidates")

@login_required
def delete_candidate(request, candidate_id):
    candidate = get_object_or_404(ShortlistedCandidate, id=candidate_id)
    candidate.delete()
    messages.success(request, f"Candidate {candidate.name} has been successfully deleted.")
    return redirect("shortlisted_candidates")

def scheduled_interviews(request):
    interviews = ScheduledInterview.objects.select_related('candidate').all()
    return render(request, 'hr/scheduled_interviews.html', {'interviews': interviews})

# def generate_interview_questions():
#     pass




def fetch_wikipedia_summary(keyword):
    """Fetch summary from Wikipedia based on extracted keyword."""
    page = wiki_api.page(keyword)
    if page.exists():
        return page.summary[:500]  # Limit to 500 characters
    return None

def generate_interview_questions(job_description, resume):
    """Generate 30+ domain-specific interview questions."""

    questions = [
        "Tell me about yourself.",
        "What are your strengths and weaknesses?",
        "Describe a challenging situation you faced at work.",
        "Where do you see yourself in five years?",
        "Why do you want to work with us?"
    ]

    # Step 1: Extract Key Topics from Job Description
    extracted_keywords = kw_model.extract_keywords(job_description, keyphrase_ngram_range=(1, 2), top_n=10)
    key_terms = [kw[0] for kw in extracted_keywords]

    # Step 2: Fetch Additional Context from Wikipedia
    knowledge_base = {}
    for term in key_terms:
        summary = fetch_wikipedia_summary(term)
        if summary:
            knowledge_base[term] = summary

    # Step 3: Generate Technical Questions based on Skills
    if resume:
        for skill in resume.skills.all():
            skill_questions = [
                f"Can you explain {skill.name} in detail?",
                f"How have you applied {skill.name} in your past projects?",
                f"What are some common challenges faced while using {skill.name}?",
                f"What are the latest trends in {skill.name}?",
                f"Can you provide a real-world example where {skill.name} was crucial?"
            ]
            questions.extend(skill_questions)

        # Step 4: Generate Experience-Based Questions
        for exp in resume.experiences.all():
            experience_questions = [
                f"Tell me about your role at {exp.company}.",
                f"What were your key responsibilities as a {exp.position}?",
                f"What was your biggest achievement at {exp.company}?",
                f"How did your experience at {exp.company} prepare you for this role?",
                f"Describe a major challenge you faced at {exp.company} and how you handled it."
            ]
            questions.extend(experience_questions)

    # Step 5: Generate JD-Based Questions
    for term, summary in knowledge_base.items():
        jd_questions = [
            f"How does {term} impact this industry?",
            f"What are the key principles of {term}?",
            f"Can you provide an example of {term} in real-world applications?",
            f"What are some of the latest advancements in {term}?",
            f"How does your experience align with the requirements for {term}?"
        ]
        questions.extend(jd_questions)

    # Shuffle and return 30 unique questions
    random.shuffle(questions)
    return questions[:30]

def interview_questions(request, interview_id):
    """View function to display generated interview questions."""
    interview = get_object_or_404(ScheduledInterview, id=interview_id)

    # Get the job description from the candidate
    job_description = interview.candidate.job_description  
    resume = Resume.objects.filter(email=interview.candidate.email).first()

    questions = generate_interview_questions(job_description, resume)  

    return render(request, 'hr/interview_questions.html', {'interview': interview, 'questions': questions})

