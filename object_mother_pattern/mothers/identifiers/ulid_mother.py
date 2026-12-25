"""
UlidMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import UTC, datetime
from random import getrandbits, randint

from value_object_pattern.usables.identifiers import UlidValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class UlidMother(BaseMother[str]):
    """
    UlidMother class is responsible for creating valid Universally Unique Lexicographically Sortable Identifier (ULID)
    values. Generated values are 26 uppercase Crockford base32 characters that hold a 48-bit millisecond timestamp,
    between the Unix epoch and now, followed by 80 random bits.

    References:
        ULID specification: https://github.com/ulid/spec

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers import UlidMother

    ulid = UlidMother.create()
    print(ulid)
    # >>> 01ARZ3NDEKTSV4RRFFQ69G5FAV
    ```
    """

    _CROCKFORD_BASE32_CHARACTERS: str = '0123456789ABCDEFGHJKMNPQRSTVWXYZ'
    _LENGTH: int = 26
    _RANDOMNESS_BITS: int = 80

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random ULID. If a specific value is provided via `value`, it is returned after validation.
        Otherwise, a random valid ULID is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid ULID.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import UlidMother

        ulid = UlidMother.create()
        print(ulid)
        # >>> 01ARZ3NDEKTSV4RRFFQ69G5FAV
        ```
        """
        if value is not None:
            UlidValueObject(value=value, title=cls.__name__)

            return value

        timestamp = randint(a=0, b=int(datetime.now(tz=UTC).timestamp() * 1000))  # noqa: S311

        return cls._encode(number=(timestamp << cls._RANDOMNESS_BITS) | getrandbits(cls._RANDOMNESS_BITS))

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid ULID value.

        Returns:
            str: Invalid ULID string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import UlidMother

        value = UlidMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _encode(cls, *, number: int) -> str:
        """
        Encode a 128-bit number as 26 Crockford base32 characters.

        Args:
            number (int): The number to encode.

        Returns:
            str: The encoded number, padded with leading zeros.
        """
        return ''.join(
            cls._CROCKFORD_BASE32_CHARACTERS[(number >> (5 * position)) & 31]
            for position in reversed(range(cls._LENGTH))
        )
