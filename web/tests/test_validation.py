from django.test import SimpleTestCase

from ..validation import (
    ParameterValidationError,
    validate_choice,
    validate_float,
    validate_int,
    validate_odd_int,
)


class IntValidationTests(SimpleTestCase):
    def test_accepts_value_in_range(self):
        self.assertEqual(validate_int("5", name="Kernel", minimum=1, maximum=10), 5)

    def test_rejects_non_numeric_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_int("abc", name="Kernel", minimum=1, maximum=10)

    def test_rejects_value_below_minimum(self):
        with self.assertRaises(ParameterValidationError):
            validate_int(0, name="Kernel", minimum=1, maximum=10)

    def test_rejects_value_above_maximum(self):
        with self.assertRaises(ParameterValidationError):
            validate_int(11, name="Kernel", minimum=1, maximum=10)


class OddIntValidationTests(SimpleTestCase):
    def test_accepts_odd_value(self):
        self.assertEqual(
            validate_odd_int(5, name="Kernel", minimum=1, maximum=10), 5
        )

    def test_rejects_even_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_odd_int(4, name="Kernel", minimum=1, maximum=10)


class FloatValidationTests(SimpleTestCase):
    def test_accepts_value_in_range(self):
        self.assertEqual(
            validate_float("1.5", name="Sigma", minimum=0, maximum=10), 1.5
        )

    def test_rejects_non_numeric_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_float("abc", name="Sigma", minimum=0, maximum=10)

    def test_rejects_infinite_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_float("inf", name="Sigma", minimum=0, maximum=10)

    def test_rejects_out_of_range_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_float(11, name="Sigma", minimum=0, maximum=10)


class ChoiceValidationTests(SimpleTestCase):
    def test_accepts_allowed_value(self):
        self.assertEqual(
            validate_choice("open", name="Operation", allowed=["open", "close"]),
            "open",
        )

    def test_rejects_unknown_value(self):
        with self.assertRaises(ParameterValidationError):
            validate_choice("erode", name="Operation", allowed=["open", "close"])
