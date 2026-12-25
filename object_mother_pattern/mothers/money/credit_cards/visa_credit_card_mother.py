"""
VisaCreditCardMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.money.credit_cards import VisaCreditCardValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import generate_luhn_number


class VisaCreditCardMother(BaseMother[str]):
    """
    Generate Visa-like card numbers for tests.

    Generated values use Visa prefixes and lengths, then compute a Luhn-valid number. Passing `value` returns the
    explicit value after validation for deterministic tests.

    Example:
    ```python
    from object_mother_pattern import VisaCreditCardMother

    card = VisaCreditCardMother.create()
    print(card)
    # >>> 4113796549670
    ```
    """

    _PREFIXES: tuple[str, ...] = ('4',)
    _LENGTHS: tuple[int, ...] = (16, 13)

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random Visa card number or return the provided value.

        Args:
            value (str | None, optional): Specific card number to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: Explicit or generated Visa-like card number.

        Example:
        ```python
        from object_mother_pattern import VisaCreditCardMother

        card = VisaCreditCardMother.create()
        print(card)
        # >>> 4968881592951755
        ```
        """
        if value is not None:
            VisaCreditCardValueObject(value=value, title=cls.__name__)
            return value

        prefix = choice(seq=cls._PREFIXES)  # noqa: S311
        length = int(choice(seq=tuple(str(length) for length in cls._LENGTHS)))  # noqa: S311
        return generate_luhn_number(prefix=prefix, length=length)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Visa card number for negative-path tests.

        Returns:
            str: Invalid card-number value.

        Example:
        ```python
        from object_mother_pattern import VisaCreditCardMother

        value = VisaCreditCardMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
