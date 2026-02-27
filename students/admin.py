from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['roll_no', 'name', 'email', 'date_of_joining', 'assessment_completed']
    search_fields = ['roll_no', 'name', 'email']
    list_filter = ['assessment_completed', 'date_of_joining']
    ordering = ['roll_no']
