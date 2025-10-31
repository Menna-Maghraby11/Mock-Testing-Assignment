import unittest
from unittest.mock import patch, Mock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):

    @patch('employee_repository.requests.get')
    def test_get_employees_success(self, mock_get):
        mock_data = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"}
        ]

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")
        employees = repo.get_employees()

        self.assertEqual(employees[0]["id"], 1)
        self.assertEqual(employees[1]["id"], 2)
        self.assertEqual(employees[2]["id"], 3)
        self.assertEqual(employees[0]["name"], "Bob")

    @patch('employee_repository.requests.get')
    def test_sorting_by_id(self, mock_get):
        mock_data = [
            {"id": 2, "name": "Charlie", "position": "Designer"},
            {"id": 1, "name": "Bob", "position": "Manager"}
        ]
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = mock_data
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")
        employees = repo.get_employees()

        ids = [emp["id"] for emp in employees]
        self.assertEqual(ids, [1, 2])

    @patch('employee_repository.requests.get')
    def test_error_handling(self, mock_get):
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        repo = EmployeeRepository("https://fakeapi.com/employees")

        with self.assertRaises(Exception):
            repo.get_employees()

if __name__ == "__main__":
    unittest.main()
