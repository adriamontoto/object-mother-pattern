"""
CurrencyCodeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.money import CurrencyCodeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import get_iso4217_alpha3_codes


class CurrencyCodeMother(BaseMother[str]):
    """
    CurrencyCodeMother class is responsible for creating valid ISO 4217 alphabetic currency code values.

    References:
        ISO 4217 currency codes: https://www.iso.org/iso-4217-currency-codes.html

    Example:
    ```python
    from object_mother_pattern.mothers.money import CurrencyCodeMother

    currency_code = CurrencyCodeMother.create()
    print(currency_code)
    # >>> EUR
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random ISO 4217 currency code. If a specific value is provided via `value`, it is returned after
        validation. Otherwise, a random valid ISO 4217 currency code is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid ISO 4217 currency code.

        Example:
        ```python
        from object_mother_pattern.mothers.money import CurrencyCodeMother

        currency_code = CurrencyCodeMother.create()
        print(currency_code)
        # >>> EUR
        ```
        """
        if value is not None:
            CurrencyCodeValueObject(value=value, title=cls.__name__)

            return value

        return choice(seq=get_iso4217_alpha3_codes())  # noqa: S311

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid ISO 4217 currency code value.

        Returns:
            str: Invalid ISO 4217 currency code string.

        Example:
        ```python
        from object_mother_pattern.mothers.money import CurrencyCodeMother

        value = CurrencyCodeMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
