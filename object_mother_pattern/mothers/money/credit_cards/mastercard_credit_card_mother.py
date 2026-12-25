"""
MastercardCreditCardMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.money.credit_cards import MastercardCreditCardValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .utils import generate_luhn_number


class MastercardCreditCardMother(BaseMother[str]):
    """
    Generate Mastercard-like card numbers for tests.

    Generated values use Mastercard prefixes and lengths, then compute a Luhn-valid number. Passing `value` returns the
    explicit value after validation for deterministic tests.

    Example:
    ```python
    from object_mother_pattern import MastercardCreditCardMother

    card = MastercardCreditCardMother.create()
    print(card)
    # >>> 2498519680507377
    ```
    """

    _PREFIXES: tuple[str, ...] = tuple(str(prefix) for prefix in range(51, 56)) + tuple(str(prefix) for prefix in range(2221, 2721))  # noqa: E501  # fmt: skip
    _LENGTH: int = 16

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random Mastercard number or return the provided value.

        Args:
            value (str | None, optional): Specific card number to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: Explicit or generated Mastercard-like card number.

        Example:
        ```python
        from object_mother_pattern import MastercardCreditCardMother

        card = MastercardCreditCardMother.create()
        print(card)
        # >>> 2609008257497499
        ```
        """
        if value is not None:
            MastercardCreditCardValueObject(value=value, title=cls.__name__)
            return value

        prefix = choice(seq=cls._PREFIXES)  # noqa: S311
        return generate_luhn_number(prefix=prefix, length=cls._LENGTH)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Mastercard number for negative-path tests.

        Returns:
            str: Invalid card-number value.

        Example:
        ```python
        from object_mother_pattern import MastercardCreditCardMother

        value = MastercardCreditCardMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
