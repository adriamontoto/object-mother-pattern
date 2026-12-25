"""
Internal value object for the `string_case` argument of the mothers.
"""

from value_object_pattern import EnumerationValueObject

from object_mother_pattern.mothers import StringCase


class StringCaseValueObject(EnumerationValueObject[StringCase]):
    """
    Ensure the provided value is a `StringCase` or the string value of one.
    """
