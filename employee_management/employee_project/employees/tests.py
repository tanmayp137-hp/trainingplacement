from django.test import TestCase
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="Tanmay",
            email="tanmay@gmail.com",
            department="Aiml",
            salary=50000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Tanmay")

    def test_employee_email(self):
        self.assertEqual(
            self.employee.email,
            "tanmay@gmail.com"
        )

    def test_employee_department(self):
        self.assertEqual(
            self.employee.department,
            "Aiml"
        )

    def test_employee_salary(self):
        self.assertEqual(
            self.employee.salary,
            50000
        )
    def test_string_representation(self):
         self.assertEqual(str(self.employee), "Tanmay")
# Create your tests here.
