
import unittest
from weather_utils import get_weather_description


class TestWeather(unittest.TestCase):

    def test_clear_sky(self):
        self.assertEqual(get_weather_description(0), "Clear Sky")

    def test_cloudy(self):
        self.assertEqual(get_weather_description(3), "Overcast")

    def test_rain(self):
        self.assertEqual(get_weather_description(61), "Slight Rain")

    def test_unknown_weather(self):
        self.assertEqual(get_weather_description(999), "Unknown Weather")


if __name__ == "__main__":
    unittest.main()
