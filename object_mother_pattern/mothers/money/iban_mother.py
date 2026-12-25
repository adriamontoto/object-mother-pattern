"""
IbanMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from string import ascii_uppercase, digits
from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.money import IbanValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import randint
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class IbanMother(BaseMother[str]):
    """
    Generate IBAN strings for tests.

    Generated values use one of the supported country lengths and compute the IBAN check digits with the mod-97
    algorithm. Spanish values also carry valid national control digits. Passing `value` returns the explicit value after
    validation, which is useful when a test needs a stable fixture. Passing `country_code` restricts generated
    values to that country.

    Example:
    ```python
    from object_mother_pattern import IbanMother

    iban = IbanMother.create(country_code='ES')
    print(iban)
    # >>> ES4409536358191043623485
    ```
    """

    _COUNTRY_LENGTHS: ClassVar[dict[str, int]] = {
        'AL': 28,
        'AT': 20,
        'BA': 20,
        'BE': 16,
        'BG': 22,
        'CH': 21,
        'CY': 28,
        'CZ': 24,
        'DE': 22,
        'DK': 18,
        'EE': 20,
        'ES': 24,
        'FI': 18,
        'FR': 27,
        'GB': 22,
        'GI': 23,
        'GR': 27,
        'HR': 21,
        'HU': 28,
        'IE': 22,
        'IL': 23,
        'IS': 26,
        'IT': 27,
        'KW': 30,
        'KZ': 20,
        'LB': 28,
        'LI': 21,
        'LT': 20,
        'LU': 20,
        'LV': 21,
        'MC': 27,
        'ME': 22,
        'MK': 19,
        'MT': 31,
        'NL': 18,
        'NO': 15,
        'PL': 28,
        'PT': 25,
        'RO': 24,
        'RS': 22,
        'SA': 24,
        'SE': 24,
        'SI': 19,
        'SK': 24,
        'TR': 26,
        'UA': 29,
    }

    _BBAN_CHARS: str = ascii_uppercase + digits
    _SPANISH_CONTROL_WEIGHTS: tuple[int, ...] = (1, 2, 4, 8, 5, 10, 9, 7, 3, 6)

    @classmethod
    @override
    def create(cls, *, value: str | None = None, country_code: str | None = None) -> str:
        """
        Create a random IBAN or return the provided value.

        Args:
            value (str | None, optional): Specific IBAN value to return. Defaults to None.
            country_code (str | None, optional): Supported country code of the generated IBAN. Defaults to None (random
            country).

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If `country_code` is not a string.
            ValueError: If `country_code` is not supported.

        Returns:
            str: Explicit or generated IBAN value.

        Example:
        ```python
        from object_mother_pattern import IbanMother

        iban = IbanMother.create(country_code='ES')
        print(iban)
        # >>> ES2200904753290187778028
        ```
        """
        if value is not None:
            IbanValueObject(value=value, title=cls.__name__)
            return value

        code = cls._pick_country(country_code=country_code)
        length = cls._COUNTRY_LENGTHS[code]
        bban_length = length - 4

        if code == 'ES':
            bban = cls._random_spanish_bban()
        else:
            bban = ''.join(cls._random_bban_char() for _ in range(bban_length))

        checksum = cls._compute_checksum(code=code, bban=bban)

        return f'{code}{checksum}{bban}'

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid IBAN value for negative-path tests.

        Returns:
            str: Invalid IBAN-shaped value.

        Example:
        ```python
        from object_mother_pattern import IbanMother

        value = IbanMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _pick_country(cls, *, country_code: str | None) -> str:
        """
        Pick and validate the country code used to generate an IBAN.

        Args:
            country_code (str | None): Optional country code to force.

        Raises:
            TypeError: If `country_code` is not a string.
            ValueError: If `country_code` is not supported.

        Returns:
            str: Supported uppercase country code.
        """
        if country_code is None:
            keys = tuple(cls._COUNTRY_LENGTHS.keys())
            index = randint(0, len(keys) - 1)  # noqa: S311
            return keys[index]

        StringValueObject(value=country_code, title=cls.__name__, parameter='country_code')

        code = country_code.upper()
        if code not in cls._COUNTRY_LENGTHS:
            raise ValueError(f'{cls.__name__} country_code <<<{country_code}>>> must be one of <<<{sorted(cls._COUNTRY_LENGTHS)}>>>.')  # noqa: E501  # fmt: skip
        return code

    @classmethod
    def _compute_checksum(cls, *, code: str, bban: str) -> str:
        """
        Compute IBAN checksum using the mod-97 algorithm.

        Args:
            code (str): Two-letter country code.
            bban (str): Basic bank account number.

        Returns:
            str: Two-digit IBAN checksum.
        """
        rearranged = f'{bban}{code}00'
        remainder = 0
        for char in rearranged:
            numeric = str(ord(char) - 55) if char.isalpha() else char
            for digit in numeric:
                remainder = (remainder * 10 + int(digit)) % 97

        checksum_value = 98 - remainder
        return f'{checksum_value:02d}'

    @classmethod
    def _random_bban_char(cls) -> str:
        """
        Create a random BBAN character.

        Returns:
            str: Random character allowed in the generated BBAN.
        """
        index = randint(0, len(cls._BBAN_CHARS) - 1)  # noqa: S311
        return cls._BBAN_CHARS[index]

    @classmethod
    def _random_spanish_bban(cls) -> str:
        """
        Create a random Spanish BBAN: bank and branch (8 digits), control digits (2) and account number (10 digits).

        Returns:
            str: Random 20-digit Spanish BBAN with valid control digits.
        """
        bank_and_branch = f'{randint(a=0, b=10**8 - 1):08d}'  # noqa: S311
        account = f'{randint(a=0, b=10**10 - 1):010d}'  # noqa: S311
        first_control = cls._spanish_control_digit(digits=f'00{bank_and_branch}')
        second_control = cls._spanish_control_digit(digits=account)

        return f'{bank_and_branch}{first_control}{second_control}{account}'

    @classmethod
    def _spanish_control_digit(cls, *, digits: str) -> int:
        """
        Compute a Spanish account control digit with the weighted mod-11 algorithm.

        Args:
            digits (str): The 10 digits covered by the control digit.

        Returns:
            int: Control digit from 0 to 9.
        """
        total = sum(int(digit) * weight for digit, weight in zip(digits, cls._SPANISH_CONTROL_WEIGHTS, strict=True))
        control = 11 - total % 11

        return {10: 1, 11: 0}.get(control, control)
