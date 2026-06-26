from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser

from .tasks import screen_resume_task

from .models import Interview
from django.utils import timezone

from .models import Job, Application
from .serializers import JobSerializer, ApplicationSerializer

@api_view(["GET"])
def job_list(request):
    jobs = Job.objects.all()

    serializer = JobSerializer(jobs, many=True)

    return Response(serializer.data)

@api_view(["GET"])
def job_detail(request, id):
    job = Job.objects.get(id=id)

    serializer = JobSerializer(job)

    return Response(serializer.data)

@api_view(["POST"])
@parser_classes([MultiPartParser, FormParser])
def apply_job(request):

    serializer = ApplicationSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=400)

    application = serializer.save()

    screen_resume_task.delay(application.id)

    return Response(
        {
            "message": "Application submitted successfully.",
            "status": "PENDING"
        },
        status=201
    )

@api_view(["GET"])
def validate_interview(request, token):

    try:
        interview = Interview.objects.get(token=token)

    except Interview.DoesNotExist:
        return Response(
            {
                "error": "Interview not found."
            },
            status=404
        )

    if timezone.now() > interview.expires_at:

        return Response(
            {
                "error": "Interview link has expired."
            },
            status=400
        )

    if interview.completed:

        return Response(
            {
                "error": "Interview already completed."
            },
            status=400
        )

    return Response(
        {
            "valid": True,
            "full_name": interview.application.full_name,
            "job_title": interview.application.job.title,
            "email": interview.application.email,
            "expires_at": interview.expires_at,
        }
    )

