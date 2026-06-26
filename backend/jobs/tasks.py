from celery import shared_task
from django.conf import settings
import time
from datetime import timedelta
from django.utils import timezone

from .models import Application, Interview
from .utils import extract_pdf_text, screen_resume
from .email_utils import (
    send_shortlisted_email,
    send_rejection_email,
)


@shared_task
def screen_resume_task(application_id):

    application = Application.objects.get(id=application_id)

    application.status = "SCREENING"
    application.save()

    time.sleep(settings.SCREENING_DELAY)

    resume_text = extract_pdf_text(application.resume.path)

    jd_text = extract_pdf_text(application.job.jd_file.path)

    result = screen_resume(
        resume_text,
        jd_text
    )

    score = result["score"]

    application.match_score = score
    application.screening_feedback = result["feedback"]

    if score >= 70:

        application.status = "SHORTLISTED"
        application.save()

        interview = Interview.objects.create(

            application=application,

            expires_at=timezone.now() + timedelta(hours=24)
        )

        send_shortlisted_email(
            application.email,
            application.job.title,
            interview.token
        )
    else:

          application.status = "REJECTED"
          application.save()

          send_rejection_email(
              application.email,
              application.job.title
          )