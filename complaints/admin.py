from django.contrib import admin
from .models import Department, Profile, Complaint, PredictionLog

admin.site.register(Department)
admin.site.register(Profile)
admin.site.register(Complaint)
admin.site.register(PredictionLog)
