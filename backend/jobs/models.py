from django.db import models
from django.core.exceptions import ValidationError
import uuid


def validate_jd_file(value):

    allowed_extensions = [
        ".pdf",
        ".doc",
        ".docx"
    ]

    file_name = value.name.lower()

    if not any(
        file_name.endswith(ext)
        for ext in allowed_extensions
    ):
        raise ValidationError(
            "Only PDF or DOCX files are allowed."
        )
    
    
class Job(models.Model):

    JOB_TYPES = [
        ("FULL_TIME", "Full Time"),
        ("INTERNSHIP", "Internship"),
        ("INTERNSHIP_PPO", "Internship + PPO"),
    ]

    title = models.CharField(max_length=255)
    department = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    experience = models.CharField(max_length=100)

    jd_file = models.FileField(
    upload_to="job_descriptions/",
    validators=[validate_jd_file]
    )

    COMPENSATION_TYPES = [
        ("SALARY", "Salary"),
        ("STIPEND", "Stipend"),
    ]

    compensation_type = models.CharField(
        max_length=20,
        choices=COMPENSATION_TYPES,
        default="SALARY"
    )
    compensation = models.CharField(max_length=100, blank=True, default="")

    description = models.TextField()
    skills = models.TextField(blank=True)

    applicants = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    overview = models.TextField(blank=True, default="")
    responsibilities = models.TextField(blank=True, default="")
    requirements = models.TextField(blank=True, default="")
    benefits = models.TextField(blank=True, default="")
    def __str__(self):
        return self.title

# jobs/models.py

class Application(models.Model):
    STATUS_CHOICES = [
    ("PENDING", "Pending"),
    ("SCREENING", "Screening"),
    ("SHORTLISTED", "Shortlisted"),
    ("INTERVIEW_SCHEDULED", "Interview Scheduled"),
    ("REJECTED", "Rejected"),
    ("OFFERED", "Offered"),
    ("HIRED", "Hired"),
]
    
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    college = models.CharField(max_length=255)

    resume = models.FileField(
        upload_to="resumes/"
    )

    status = models.CharField(
    max_length=20,
    choices=STATUS_CHOICES,
    default="PENDING"
)

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

    match_score = models.FloatField(
    null=True,
    blank=True
    )

    screening_feedback = models.TextField(
        blank=True
    )

    class Meta:
        unique_together = (
            "job",
            "email",
        )

    def __str__(self):
        return f"{self.full_name} - {self.job.title}"
    


class Interview(models.Model):

    application = models.OneToOneField(
        "Application",
        on_delete=models.CASCADE
    )

    token = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )

    expires_at = models.DateTimeField()

    started = models.BooleanField(default=False)

    completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.application.full_name
    