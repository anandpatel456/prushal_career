import time
from django.conf import settings
from .utils import extract_pdf_text, screen_resume
from .email_utils import (
    send_rejection_email,
    send_shortlisted_email
)


def background_screening(application):

    # Wait for the specified delay
    time.sleep(settings.SCREENING_DELAY)

    try:

        application.status = "SCREENING"
        application.save()

        resume_text = extract_pdf_text(
            application.resume.path
        )

        jd_text = extract_pdf_text(
            application.job.jd_file.path
        )

        result = screen_resume(
            resume_text,
            jd_text
        )

        score = result.get("score", 0)
        feedback = result.get("feedback", "")

        application.match_score = score
        application.screening_feedback = feedback

        if score >= 70:

            application.status = "SHORTLISTED"

            send_shortlisted_email(
                application.email,
                application.job.title
            )

        else:

            application.status = "REJECTED"

            send_rejection_email(
                application.email,
                application.job.title
            )

        application.save()

    except Exception as e:

        print("Background Screening Error:", e)

        application.status = "PENDING"
        application.save()