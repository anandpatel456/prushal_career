from django.contrib import admin
from .models import Job, Application

admin.site.register(Job)
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "job",
        "status",
        "match_score",
        "applied_at",
    )