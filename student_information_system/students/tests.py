from django.test import TestCase
from django.urls import reverse

from .forms import StudentForm
from .models import Student


class StudentFormTests(TestCase):
    def test_form_accepts_a_valid_student(self):
        form = StudentForm(
            data={
                'first_name': 'Ana',
                'middle_name': 'Reyes',
                'last_name': 'Santos',
                'age': 20,
                'course': 'BSIT',
                'email': 'ana.santos@example.com',
                'year_level': 2,
                'student_id': '23-SC-0001',
            }
        )

        self.assertTrue(form.is_valid(), form.errors)


class StudentViewsTests(TestCase):
    def test_portal_home_loads(self):
        response = self.client.get(reverse('portal_home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Academic Management Portal')

    def test_create_and_filter_students(self):
        response = self.client.post(
            reverse('student_create'),
            data={
                'first_name': 'Ana',
                'middle_name': '',
                'last_name': 'Santos',
                'age': 20,
                'course': 'BSIT',
                'email': 'ana.santos@example.com',
                'year_level': 2,
                'student_id': '23-SC-0001',
            },
        )

        self.assertRedirects(response, reverse('student_list'))
        self.assertTrue(Student.objects.filter(student_id='23-SC-0001').exists())

        response = self.client.get(reverse('student_list'), {'q': 'Santos', 'course': 'BSIT'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ana')
        self.assertContains(response, '23-SC-0001')

    def test_update_and_delete_student(self):
        student = Student.objects.create(
            first_name='Ana',
            last_name='Santos',
            age=20,
            course='BSIT',
            email='ana.santos@example.com',
            year_level=2,
            student_id='23-SC-0001',
        )

        response = self.client.post(
            reverse('student_update', args=[student.pk]),
            data={
                'first_name': 'Anne',
                'middle_name': 'Reyes',
                'last_name': 'Santos',
                'age': 21,
                'course': 'BSOA',
                'email': 'anne.santos@example.com',
                'year_level': 3,
                'student_id': '23-SC-0001',
            },
        )

        self.assertRedirects(response, reverse('student_list'))
        student.refresh_from_db()
        self.assertEqual(student.first_name, 'Anne')
        self.assertEqual(student.course, 'BSOA')

        response = self.client.get(reverse('student_delete', args=[student.pk]))
        self.assertEqual(response.status_code, 200)
        response = self.client.post(reverse('student_delete', args=[student.pk]))
        self.assertRedirects(response, reverse('student_list'))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())
