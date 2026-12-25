"""
PhoneNumberMother module for Spanish phone number values.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables.identifiers.world.europe.spain import PhoneNumberValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class PhoneNumberMother(BaseMother[str]):
    """
    PhoneNumberMother class is responsible for creating valid Spanish phone number values. A Spanish phone number has
    nine digits, starting with 6 or 7 for mobile numbers and with 8 or 9 for landline numbers. It can be preceded by the
    `+34`, `34`, or `0034` country prefix, and its digits can be grouped with spaces or hyphens.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

    phone_number = PhoneNumberMother.create()
    print(phone_number)
    # >>> +34 612 345 678
    ```
    """

    _MOBILE_FIRST_DIGITS: ClassVar[str] = '67'
    _LANDLINE_FIRST_DIGITS: ClassVar[str] = '89'
    _FIRST_DIGITS: ClassVar[str] = _MOBILE_FIRST_DIGITS + _LANDLINE_FIRST_DIGITS
    _COUNTRY_PREFIXES: ClassVar[tuple[str, ...]] = ('', '+34 ', '+34', '34 ', '34', '0034 ', '0034')
    _DIGIT_SEPARATORS: ClassVar[tuple[str, ...]] = (' ', '-')
    _DIGIT_GROUPINGS: ClassVar[tuple[tuple[int, ...], ...]] = ((9,), (3, 3, 3), (3, 2, 2, 2))

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random valid Spanish phone number. If a specific phone number value is provided via `value`, it is
        returned after validation. Otherwise, a random valid mobile or landline phone number is generated, with or
        without country prefix and with or without digit separators.

        Args:
            value (str | None, optional): Specific Spanish phone number value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid Spanish phone number.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.create()
        print(phone_number)
        # >>> 0034 912-345-678
        ```
        """
        if value is not None:
            PhoneNumberValueObject(value=value, title=cls.__name__)

            return value

        return cls._phone_number(first_digits=cls._FIRST_DIGITS)

    @classmethod
    def mobile(cls) -> str:
        """
        Create a random valid Spanish mobile phone number, starting with 6 or 7, with or without country prefix and
        with or without digit separators.

        Returns:
            str: A valid Spanish mobile phone number.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.mobile()
        print(phone_number)
        # >>> 612 34 56 78
        ```
        """
        return cls._phone_number(first_digits=cls._MOBILE_FIRST_DIGITS)

    @classmethod
    def landline(cls) -> str:
        """
        Create a random valid Spanish landline phone number, starting with 8 or 9, with or without country prefix and
        with or without digit separators.

        Returns:
            str: A valid Spanish landline phone number.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.landline()
        print(phone_number)
        # >>> +34912345678
        ```
        """
        return cls._phone_number(first_digits=cls._LANDLINE_FIRST_DIGITS)

    @classmethod
    def with_plus_34_prefix(cls) -> str:
        """
        Create a random valid Spanish phone number with the `+34` country prefix followed by a space.

        Returns:
            str: A valid Spanish phone number with the `+34` country prefix.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.with_plus_34_prefix()
        print(phone_number)
        # >>> +34 612345678
        ```
        """
        return f'+34 {cls._national_number(first_digits=cls._FIRST_DIGITS)}'

    @classmethod
    def with_34_prefix(cls) -> str:
        """
        Create a random valid Spanish phone number with the `34` country prefix followed by a space.

        Returns:
            str: A valid Spanish phone number with the `34` country prefix.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.with_34_prefix()
        print(phone_number)
        # >>> 34 612 345 678
        ```
        """
        return f'34 {cls._national_number(first_digits=cls._FIRST_DIGITS)}'

    @classmethod
    def with_0034_prefix(cls) -> str:
        """
        Create a random valid Spanish phone number with the `0034` international prefix followed by a space.

        Returns:
            str: A valid Spanish phone number with the `0034` international prefix.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.with_0034_prefix()
        print(phone_number)
        # >>> 0034 612-34-56-78
        ```
        """
        return f'0034 {cls._national_number(first_digits=cls._FIRST_DIGITS)}'

    @classmethod
    def without_country_code(cls) -> str:
        """
        Create a random valid Spanish phone number without a country prefix, with or without digit separators.

        Returns:
            str: A valid Spanish phone number without a country prefix.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        phone_number = PhoneNumberMother.without_country_code()
        print(phone_number)
        # >>> 612345678
        ```
        """
        return cls._national_number(first_digits=cls._FIRST_DIGITS)

    @classmethod
    def _phone_number(cls, *, first_digits: str) -> str:
        """
        Create a random valid Spanish phone number whose national number starts with one of `first_digits`, with a
        random country prefix (or none) and a random digit grouping.

        Args:
            first_digits (str): Allowed first digits of the national number.

        Returns:
            str: A valid Spanish phone number.
        """
        national_number = cls._national_number(first_digits=first_digits)
        country_prefix = choice(seq=cls._COUNTRY_PREFIXES)  # noqa: S311

        return f'{country_prefix}{national_number}'

    @classmethod
    def _national_number(cls, *, first_digits: str) -> str:
        """
        Create a random valid Spanish national phone number (nine digits) whose first digit is one of `first_digits`,
        with a random digit grouping.

        Args:
            first_digits (str): Allowed first digits of the national number.

        Returns:
            str: A valid Spanish national phone number.
        """
        digits = f'{choice(seq=first_digits)}{StringMother.numeric(min_length=8, max_length=8)}'  # noqa: S311
        grouping = choice(seq=cls._DIGIT_GROUPINGS)  # noqa: S311
        separator = choice(seq=cls._DIGIT_SEPARATORS)  # noqa: S311

        groups = []
        start = 0
        for length in grouping:
            groups.append(digits[start : start + length])
            start += length

        return separator.join(groups)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Spanish phone number value.

        Returns:
            str: Invalid Spanish phone number string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import PhoneNumberMother

        value = PhoneNumberMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
