from django.core.mail import send_mail


def send_rejection_email(email, job_title):

    send_mail(
        subject="Application Update",

        message=f"""
Dear Candidate,

Thank you for applying for the position of {job_title}.

After carefully reviewing your resume, we regret to inform you that your profile does not match our current requirements.

We appreciate your interest in Prushal Technology and encourage you to apply for future opportunities.

Best Regards,
Prushal Technology Recruitment Team
        """,

        from_email=None,
        recipient_list=[email],
        fail_silently=False,
    )


def send_shortlisted_email(email, job_title, interview_token):

    interview_link = (
        f"http://localhost:3000/interview-bot/{interview_token}"
    )

    send_mail(
        subject=f"Congratulations! You've Been Shortlisted for {job_title}",

        message=f"""
Dear Candidate,

Congratulations!

We are pleased to inform you that your resume has been shortlisted for the position of {job_title} at Prushal Technology.

The next stage of the recruitment process is an AI-powered interview.

To begin your interview, please click the secure link below:

{interview_link}

IMPORTANT:
• This interview link is valid for 24 hours only.
• You can attempt the interview only once.
• Please ensure you have a stable internet connection.
• Keep your camera and microphone enabled throughout the interview.
• The interview will be based on your resume and the job description.

If the interview is not completed within 24 hours, the link will expire automatically.

We wish you the very best.

Regards,
Prushal Technology Recruitment Team
        """,

        from_email=None,
        recipient_list=[email],
        fail_silently=False,
    )