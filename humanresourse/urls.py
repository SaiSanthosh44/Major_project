from django.urls import path
from humanresourse.views import *

urlpatterns = [
    path('hrhome/', hrhome, name='hrhome'),
    path('hr_jd/', hr_jd, name='hr_jd'),
    path("shortlist_candidate/", shortlist_candidate, name="shortlist_candidate"),
    path('shortlisted_candidates/', shortlisted_candidates, name='shortlisted_candidates'),
    path("schedule_interview/", schedule_interview, name="schedule_interview"),
    path("delete_candidate/<int:candidate_id>/", delete_candidate, name="delete_candidate"),
    path('scheduled-interviews/', scheduled_interviews, name='scheduled_interviews'),
    path('interview_questions/<int:interview_id>/', interview_questions, name='interview_questions'),
]   