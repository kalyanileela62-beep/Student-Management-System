from django.test import TestCase
from django.urls import reverse

from .models import Student


class StudentManagementTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            name='Asha Rao',
            roll_number='STU-001',
            email='asha@example.com',
            phone_number='555-0101',
            department='Science',
        )

    def test_list_searches_by_name_and_roll_number(self):
        response = self.client.get(reverse('studentapp:student_list'), {'q': 'asha'})
        self.assertContains(response, 'Asha Rao')

        response = self.client.get(reverse('studentapp:student_list'), {'q': 'STU-001'})
        self.assertContains(response, 'Asha Rao')

        response = self.client.get(reverse('studentapp:student_list'), {'q': 'missing'})
        self.assertNotContains(response, 'Asha Rao')

    def test_create_student(self):
        response = self.client.post(reverse('studentapp:student_create'), {
            'name': 'Ben Lee',
            'roll_number': 'STU-002',
            'email': 'ben@example.com',
            'phone_number': '555-0102',
            'department': 'Arts',
        })
        self.assertRedirects(
            response,
            reverse('studentapp:student_detail', kwargs={'pk': Student.objects.get(
                roll_number='STU-002'
            ).pk}),
        )

    def test_update_student(self):
        response = self.client.post(
            reverse('studentapp:student_update', kwargs={'pk': self.student.pk}),
            {
                'name': 'Asha Rao',
                'roll_number': 'STU-001',
                'email': 'asha@example.com',
                'phone_number': '555-0199',
                'department': 'Mathematics',
            },
        )
        self.assertRedirects(
            response,
            reverse('studentapp:student_detail', kwargs={'pk': self.student.pk}),
        )
        self.student.refresh_from_db()
        self.assertEqual(self.student.phone_number, '555-0199')
        self.assertEqual(self.student.department, 'Mathematics')

    def test_delete_requires_post_and_removes_record(self):
        delete_url = reverse('studentapp:student_delete', kwargs={'pk': self.student.pk})
        response = self.client.get(delete_url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Student.objects.filter(pk=self.student.pk).exists())

        response = self.client.post(delete_url)
        self.assertRedirects(response, reverse('studentapp:student_list'))
        self.assertFalse(Student.objects.filter(pk=self.student.pk).exists())
