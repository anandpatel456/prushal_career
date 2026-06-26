from django.urls import path
from .views import apply_job, job_detail, job_list, validate_interview

urlpatterns = [
    path("", job_list),
    path("<int:id>/", job_detail),
    path("apply/", apply_job),
    path(
        "interviews/validate/<uuid:token>/",
        validate_interview,
        name="validate-interview",
    ),
]