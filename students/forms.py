from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Course, Student

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"autocomplete": "username"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}))

class DateInput(forms.DateInput):
    input_type = "date"

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "first_name", "last_name", "email", "phone", "date_of_birth",
            "enrollment_date", "status", "courses", "notes",
        ]
        widgets = {
            "date_of_birth": DateInput(),
            "enrollment_date": DateInput(),
            "courses": forms.CheckboxSelectMultiple(),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_enrollment_date(self):
        value = self.cleaned_data["enrollment_date"]
        if value > timezone.localdate():
            raise ValidationError("Enrollment date cannot be in the future.")
        return value

    def clean_date_of_birth(self):
        value = self.cleaned_data.get("date_of_birth")
        if value and value >= timezone.localdate():
            raise ValidationError("Date of birth must be in the past.")
        return value

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["name", "code", "description", "duration_weeks"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
