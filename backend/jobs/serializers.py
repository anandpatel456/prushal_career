from rest_framework import serializers
from .models import Job, Application
import re


class JobSerializer(serializers.ModelSerializer):
    posted = serializers.SerializerMethodField()
    job_type_display = serializers.CharField(
        source="get_job_type_display",
        read_only=True
    )

    class Meta:
        model = Job
        fields = "__all__"

    def get_posted(self, obj):
        return obj.created_at.strftime("%d %b %Y")


class ApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = "__all__"
        validators = []

    def validate_full_name(self, value):

        if not re.match(r"^[A-Za-z ]{3,50}$", value):
            raise serializers.ValidationError(
                "Name should contain only letters and spaces."
            )

        return value

    def validate_email(self, value):

        email_regex = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"

        if not re.match(email_regex, value):
            raise serializers.ValidationError(
                "Enter a valid email address."
            )

        return value

    def validate_phone(self, value):

        if not re.match(r"^[6-9]\d{9}$", value):
            raise serializers.ValidationError(
                "Enter a valid 10 digit phone number."
            )

        return value

    def validate_college(self, value):

        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "College name is too short."
            )

        return value

    def validate_resume(self, value):

        if not value.name.lower().endswith(".pdf"):
            raise serializers.ValidationError(
                "Only PDF resumes are allowed."
            )

        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "Resume size should be less than 5MB."
            )

        return value
    
    def validate(self, attrs):

        job = attrs.get("job")
        email = attrs.get("email")

        if Application.objects.filter(
            job=job,
            email=email
        ).exists():

            raise serializers.ValidationError({
                "email": "You have already applied for this job."
            })

        return attrs