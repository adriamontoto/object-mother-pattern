"""
DiscoverCreditCardMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables import StringValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import generate_luhn_number


class DiscoverCreditCardMother(BaseMother[str]):
    """
    Generate Discover-like card numbers for tests.

    Generated values use Discover prefixes and lengths, then compute a Luhn-valid number. Passing `value` returns the
    explicit value after type validation for deterministic tests.

    Example:
    ```python
    from object_mother_pattern import DiscoverCreditCardMother

    card = DiscoverCreditCardMother.create()
    print(card)
    # >>> 6452217131881534
    ```
    """

    _PREFIXES: tuple[str, ...] = ('6011', '65', *(str(prefix) for prefix in range(644, 650)))
    _LENGTH: int = 16

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random Discover card number or return the provided value.

        Args:
            value (str | None, optional): Specific card number to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.

        Returns:
            str: Explicit or generated Discover-like card number.

        Example:
        ```python
        from object_mother_pattern import DiscoverCreditCardMother

        card = DiscoverCreditCardMother.create()
        print(card)
        # >>> 6511588579180020
        ```
        """
        if value is not None:
            StringValueObject(value=value, title=cls.__name__)
            return value

        prefix = choice(seq=cls._PREFIXES)  # noqa: S311
        return generate_luhn_number(prefix=prefix, length=cls._LENGTH)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Discover card number for negative-path tests.

        Returns:
            str: Invalid card-number value.

        Example:
        ```python
        from object_mother_pattern import DiscoverCreditCardMother

        value = DiscoverCreditCardMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
