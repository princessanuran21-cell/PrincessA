from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Teacher, next_teacher_id


class TeacherModelTests(TestCase):
    databases = '__all__'

    def test_first_teacher_id_starts_at_one(self):
        teacher = Teacher.objects.create(
            first_name='Maria',
            last_name='Cruz',
            email='maria.cruz@example.com',
            department='Science',
        )

        self.assertEqual(teacher.teacher_id, f'TC-{date.today().year}-001')
        self.assertEqual(next_teacher_id(), f'TC-{date.today().year}-002')


class TeacherViewsTests(TestCase):
    databases = '__all__'

    def test_create_and_filter_teachers(self):
        response = self.client.post(
            reverse('teacher_create'),
            data={
                'first_name': 'Maria',
                'last_name': 'Cruz',
                'email': 'maria.cruz@example.com',
                'department': 'Science',
                'contact_number': '09171234567',
            },
        )

        self.assertRedirects(response, reverse('teacher_list'))
        teacher = Teacher.objects.get(email='maria.cruz@example.com')
        self.assertEqual(teacher.teacher_id, f'TC-{date.today().year}-001')

        response = self.client.get(reverse('teacher_list'), {'department': 'Science'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Maria')
        self.assertContains(response, teacher.teacher_id)

    def test_update_and_delete_teacher(self):
        teacher = Teacher.objects.create(
            first_name='Maria',
            last_name='Cruz',
            email='maria.cruz@example.com',
            department='Science',
        )

        response = self.client.post(
            reverse('teacher_update', args=[teacher.pk]),
            data={
                'first_name': 'Marie',
                'last_name': 'Cruz',
                'email': 'marie.cruz@example.com',
                'department': 'Mathematics',
                'contact_number': '09171234567',
            },
        )

        self.assertRedirects(response, reverse('teacher_list'))
        teacher.refresh_from_db()
        self.assertEqual(teacher.first_name, 'Marie')
        self.assertEqual(teacher.department, 'Mathematics')

        response = self.client.get(reverse('teacher_delete', args=[teacher.pk]))
        self.assertEqual(response.status_code, 200)
        response = self.client.post(reverse('teacher_delete', args=[teacher.pk]))
        self.assertRedirects(response, reverse('teacher_list'))
        self.assertFalse(Teacher.objects.filter(pk=teacher.pk).exists())
