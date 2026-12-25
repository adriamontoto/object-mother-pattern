"""
PhoneCodeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.identifiers.world import PhoneCodeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_phone_codes


class PhoneCodeMother(BaseMother[str]):
    """
    PhoneCodeMother class is responsible for creating valid phone code values.

    References:
        Phone country codes: https://en.wikipedia.org/wiki/List_of_country_calling_codes

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import PhoneCodeMother

    phone_code = PhoneCodeMother.create()
    print(phone_code)
    # >>> +34
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random valid phone code. If a specific phone code value is provided via `value`, it is returned after
        validation. Otherwise, a random valid phone code is generated.

        Args:
            value (str | None, optional): Specific phone code value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid phone code.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import PhoneCodeMother

        phone_code = PhoneCodeMother.create()
        print(phone_code)
        # >>> +34
        ```
        """
        if value is not None:
            PhoneCodeValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=get_phone_codes())  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid phone code value.

        Returns:
            str: Invalid phone code string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import PhoneCodeMother

        value = PhoneCodeMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
