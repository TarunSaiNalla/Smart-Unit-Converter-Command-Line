import unittest

from converter import convert_length, convert_weight, convert_temperature


class TestLengthConversions(unittest.TestCase):
    def test_kilometers_to_meters(self):
        self.assertAlmostEqual(convert_length(2, "km", "m"), 2000)

    def test_inches_to_centimeters(self):
        self.assertAlmostEqual(convert_length(10, "inch", "cm"), 25.4)


class TestWeightConversions(unittest.TestCase):
    def test_kilograms_to_grams(self):
        self.assertAlmostEqual(convert_weight(1.5, "kg", "g"), 1500)

    def test_pounds_to_kilograms(self):
        self.assertAlmostEqual(convert_weight(1, "lb", "kg"), 0.45359237)


class TestTemperatureConversions(unittest.TestCase):
    def test_celsius_to_fahrenheit(self):
        self.assertAlmostEqual(convert_temperature(100, "C", "F"), 212)

    def test_below_absolute_zero_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(-1, "K", "C")

    def test_unknown_unit_is_rejected(self):
        with self.assertRaises(ValueError):
            convert_temperature(25, "X", "C")


if __name__ == "__main__":
    unittest.main()
