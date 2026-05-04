import unittest
from unittest.mock import patch
from src.vector import Vector
from src.circle import Circle


class DecoratorsUnitTest(unittest.TestCase):

    @patch("builtins.print")
    def test_cached_values_of_vector(self, mock_print):
        self.assertEqual(0, mock_print.call_count)

        vector = Vector(9, 2, 6)
        self.assertEqual(11, vector.magnitude)
        self.assertEqual(1, mock_print.call_count)
        mock_print.assert_called_with("computing magnitude")

        self.assertEqual(11, vector.magnitude)
        self.assertEqual(1, mock_print.call_count)

        vector.y = 18

        self.assertEqual(21, vector.magnitude)
        self.assertEqual(2, mock_print.call_count)
        mock_print.assert_called_with("computing magnitude")

        self.assertEqual(21, vector.magnitude)
        self.assertEqual(2, mock_print.call_count)

        vector.color = "red"

        self.assertEqual(21, vector.magnitude)
        self.assertEqual(2, mock_print.call_count)

    @patch("builtins.print")
    def test_cached_values_for_different_instances_of_vector(self, mock_print):
        self.assertEqual(0, mock_print.call_count)

        Vector(9, 2, 6).magnitude
        Vector(9, 2, 6).magnitude

        self.assertEqual(2, mock_print.call_count)

    def test_circle_radius_and_diameter_properties(self):
        circle = Circle()
        self.assertEqual(2, circle.diameter)
        self.assertEqual(1, circle.radius)

        circle.diameter = 3
        self.assertEqual(3, circle.diameter)
        self.assertEqual(1.5, circle.radius)

        del circle.diameter
        self.assertEqual(0, circle.diameter)
        self.assertEqual(0, circle.radius)


if __name__ == "__main__":
    unittest.main()
