from datetime import date, timedelta
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Course, Student

class StudentManagementTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="portfolio", password="StrongPass123!")
        self.client.login(username="portfolio", password="StrongPass123!")

    def test_dashboard_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_student_create_and_course_assignment(self):
        course = Course.objects.create(name="Python", code="PY101")
        response = self.client.post(reverse("student_create"), {
            "first_name": "Asha", "last_name": "Rao", "email": "asha@example.com",
            "phone": "9876543210", "enrollment_date": date.today().isoformat(),
            "status": "active", "courses": [course.pk], "notes": "",
        })
        self.assertEqual(response.status_code, 302)
        student = Student.objects.get(email="asha@example.com")
        self.assertTrue(student.courses.filter(pk=course.pk).exists())

    def test_student_search(self):
        Student.objects.create(
            first_name="Mira", last_name="Das", email="mira@example.com",
            enrollment_date=date.today(),
        )
        response = self.client.get(reverse("student_list"), {"q": "Mira"})
        self.assertContains(response, "Mira Das")
