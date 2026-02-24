from django.db import models
from django.contrib.auth.models import User

class Resume(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  
    name = models.CharField(max_length=255)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    address = models.TextField()

class Skill(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=255)

class Experience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="experiences")
    company = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    duration = models.CharField(max_length=255)

class Certificate(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="certificates")
    name = models.CharField(max_length=255)
    issued_by = models.CharField(max_length=255)

class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name="education")
    institution = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    year = models.CharField(max_length=4)

class ShortlistedCandidate(models.Model):
    job_description = models.TextField()
    name = models.CharField(max_length=255)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    shortlisted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
    
class ScheduledInterview(models.Model):
    candidate = models.ForeignKey(ShortlistedCandidate, on_delete=models.CASCADE)
    interview_date = models.DateField()
    interview_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Interview for {self.candidate.name} on {self.interview_date} at {self.interview_time}"
