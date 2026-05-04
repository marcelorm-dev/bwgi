import unittest
from src.file_reader import last_lines


class MainUnitTest(unittest.TestCase):

    def test_iterate_over_file_with_default_chunck_size(self):
        lines = last_lines("./tests/example.txt")

        try:
            self.assertEqual("And one more row here\n", next(lines))
            self.assertEqual("Just another row\n", next(lines))
            self.assertEqual("Row one\n", next(lines))
            next(lines)
        except StopIteration:
            print("The iterator is empty.")

    def test_iterate_over_file_with_limited_chunck_sizes_for_one_line(self):
        lines = last_lines("./tests/example.txt", 10)

        try:
            self.assertEqual("Row one\n", next(lines))
            next(lines)
        except StopIteration:
            print("The iterator is empty.")

    def test_iterate_over_file_with_limited_chunck_sizes_for_two_lines(self):
        lines = last_lines("./tests/example.txt", 25)

        try:
            self.assertEqual("Just another row\n", next(lines))
            self.assertEqual("Row one\n", next(lines))
            next(lines)
        except StopIteration:
            print("The iterator is empty.")


if __name__ == "__main__":
    unittest.main()
