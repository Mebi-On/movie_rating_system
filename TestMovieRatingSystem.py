import unittest
from movie_rating_system import *

class TestMovieRatingSystem(unittest.TestCase):
    def setUp(self):
        global dict
        dict.clear()

    def test_add_movie_to_dictionary(self):
        actual = add_movie("Koto Aye")
        expected = "Movie 'Koto Aye' added"
        self.assertEqual(actual, expected)
        self.assertIn("Koto Aye", dict)

    def test_add_duplicate_movie_to_dictionary(self):
        add_movie("Koto Aye")
        result = add_movie("Koto Aye")
        self.assertEqual(result, "Movie already exists")

    def test_rate_movie(self):
        add_movie("Koto Aye")
        actual = rate_movie("Koto Aye", 5)
        expected = "Rating 5 added for 'Koto Aye'"
        self.assertEqual(actual, expected)

    def test_rate_nonexistent_movie(self):
        result = rate_movie("Nonexistent", 4)
        self.assertEqual(result, "Movie 'Nonexistent' not found")

    def test_rate_movie_invalid_rating_below_1(self):
        add_movie("Koto Aye")
        result = rate_movie("Koto Aye", 0)
        self.assertEqual(result, "Rating must be between 1 and 5")
        self.assertEqual(dict["Koto Aye"], [])  # No rating added

    def test_rate_movie_invalid_rating_above_5(self):
        add_movie("Koto Aye")
        result = rate_movie("Koto Aye", 6)
        self.assertEqual(result, "Rating must be between 1 and 5")
        self.assertEqual(dict["Koto Aye"], [])

    def test_rate_movie_multiple_ratings(self):
        add_movie("Koto Aye")
        rate_movie("Koto Aye", 5)
        rate_movie("Koto Aye", 4)
        rate_movie("Koto Aye", 3)
        self.assertEqual(dict["Koto Aye"], [5, 4, 3])

    def test_average_movie_rating(self):
        add_movie("Koto Aye")
        rate_movie("Koto Aye", 5)
        rate_movie("Koto Aye", 4)
        rate_movie("Koto Aye", 3)
        actual = average_movie_rating("Koto Aye")
        self.assertEqual(actual, 4.0)

    def test_average_movie_rating_no_ratings(self):
        add_movie("Koto Aye")
        actual = average_movie_rating("Koto Aye")
        self.assertEqual(actual, None)

    def test_average_movie_rating_nonexistent(self):
        actual = average_movie_rating("Nonexistent")
        self.assertEqual(actual, None)

    def test_average_rating_all_movies(self):
        add_movie("Koto Aye")
        add_movie("Interstellar")
        rate_movie("Koto Aye", 5)
        rate_movie("Koto Aye", 4)
        rate_movie("Interstellar", 3)
        actual = average_rating_all_movies()
        self.assertEqual(actual, 3.75)

    def test_average_rating_all_movies_empty(self):
        actual = average_rating_all_movies()
        self.assertEqual(actual, None)

    def test_average_rating_all_movies_no_ratings(self):
        add_movie("Koto Aye")
        add_movie("Interstellar")
        actual = average_rating_all_movies()
        self.assertEqual(actual, None)

    def test_is_valid_input_valid(self):
        self.assertEqual(is_valid_input("5"), 5)
        self.assertEqual(is_valid_input("0"), 0)
        self.assertEqual(is_valid_input("123"), 123)

    def test_is_valid_input_invalid(self):
        self.assertEqual(is_valid_input("abc"), None)
        self.assertEqual(is_valid_input("5.5"), None)
        self.assertEqual(is_valid_input(""), None)
        self.assertEqual(is_valid_input("  "), None)


if __name__ == '__main__':
    unittest.main()
