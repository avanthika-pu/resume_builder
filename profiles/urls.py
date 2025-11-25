from django.urls import path
from .views import *

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("resumes/", ResumeListCreateView.as_view()),
    path("resumes/<int:pk>/", ResumeDetailView.as_view()),

    path("resumes/<int:resume_id>/education/", EducationListCreate.as_view()),
    path("resumes/<int:resume_id>/experience/", ExperienceListCreate.as_view()),
    path("resumes/<int:resume_id>/skills/", SkillListCreate.as_view()),
]
