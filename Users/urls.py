from django.urls import path
from Users.views import *

urlpatterns = [
    path('userhome/', userhome, name='userhome'),
    path('resume/', resume_view, name='resume'),
    path('user_Ats/', user_Ats, name='user_Ats'),
]