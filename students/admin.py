from django.contrib import admin
from .models import Course, Student

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "duration_weeks", "created_at")
    search_fields = ("code", "name")
    ordering = ("name",)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone", "status", "enrollment_date")
    list_filter = ("status", "enrollment_date", "courses")
    search_fields = ("first_name", "last_name", "email", "phone")
    filter_horizontal = ("courses",)
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "enrollment_date"
