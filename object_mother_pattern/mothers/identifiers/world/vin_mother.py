"""
VinMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables.identifiers.world import VinValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class VinMother(BaseMother[str]):
    """
    VinMother class is responsible for creating valid Vehicle Identification Number (VIN) values. The generated VINs
    are 17 characters long, use only capital letters (excluding I, O and Q) and digits, use a valid model year
    character at position 10 and have a valid ISO 3779 / North American check digit at position 9.

    References:
        Vehicle Identification Number: https://en.wikipedia.org/wiki/Vehicle_identification_number

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.world import VinMother

    vin = VinMother.create()
    print(vin)
    # >>> 1HGBH41JXMN109186
    ```
    """

    _VIN_CHARACTERS: str = '0123456789ABCDEFGHJKLMNPRSTUVWXYZ'
    _MODEL_YEAR_CHARACTERS: str = '123456789ABCDEFGHJKLMNPRSTVWXY'
    _CHECK_DIGIT_CHARACTERS: str = '0123456789X'
    _CHECK_DIGIT_POSITION: int = 8
    _MODEL_YEAR_POSITION: int = 9
    _TRANSLITERATION: ClassVar[dict[str, int]] = {
        **{digit: int(digit) for digit in '0123456789'},
        'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6, 'G': 7, 'H': 8,
        'J': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'P': 7, 'R': 9,
        'S': 2, 'T': 3, 'U': 4, 'V': 5, 'W': 6, 'X': 7, 'Y': 8, 'Z': 9,
    }  # fmt: skip
    _WEIGHTS: tuple[int, ...] = (8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2)

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random valid Vehicle Identification Number. If a specific VIN value is provided via `value`, it is
        returned after validation. Otherwise, a random valid VIN with a valid check digit is generated.

        Args:
            value (str | None, optional): Specific VIN value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid Vehicle Identification Number.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import VinMother

        vin = VinMother.create()
        print(vin)
        # >>> 1HGBH41JXMN109186
        ```
        """
        if value is not None:
            VinValueObject(value=value, title=cls.__name__)

            return value

        characters = [choice(seq=cls._VIN_CHARACTERS) for _ in range(len(cls._WEIGHTS))]  # noqa: S311
        characters[cls._MODEL_YEAR_POSITION] = choice(seq=cls._MODEL_YEAR_CHARACTERS)  # noqa: S311
        characters[cls._CHECK_DIGIT_POSITION] = cls._calculate_check_digit(vin=''.join(characters))

        return ''.join(characters)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Vehicle Identification Number value.

        Returns:
            str: Invalid Vehicle Identification Number string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.world import VinMother

        value = VinMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _calculate_check_digit(cls, *, vin: str) -> str:
        """
        Calculate the ISO 3779 / North American check digit of a 17 character VIN. The character at the check digit
        position is ignored because its weight is 0.

        Args:
            vin (str): The 17 character VIN.

        Returns:
            str: The check digit, a digit from 0 to 9 or 'X' for 10.
        """
        total = sum(
            cls._TRANSLITERATION[character] * weight for character, weight in zip(vin, cls._WEIGHTS, strict=True)
        )

        return cls._CHECK_DIGIT_CHARACTERS[total % 11]
