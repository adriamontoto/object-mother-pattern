"""
DniMother module for Spanish National Identity Document (DNI).
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import assert_never

from value_object_pattern.usables.identifiers.world.europe.spain import DniValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, randint
from object_mother_pattern.mothers import StringCase
from object_mother_pattern.mothers._string_case_value_object import StringCaseValueObject
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class DniMother(BaseMother[str]):
    """
    DniMother class is responsible for creating valid Spanish National Identity Document (DNI) values. A valid Spanish
    DNI consists of 8 digits followed by a letter. The letter is calculated using a specific algorithm and serves as a
    validation check digit.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import DniMother

    dni = DniMother.create()
    print(dni)
    # >>> 52714561X
    ```
    """

    _DNI_LETTERS: str = 'TRWAGMYFPDXBNJZSQVHLCKE'
    _MIN_NUMBER: int = 0
    _MAX_NUMBER: int = 99999999

    @classmethod
    @override
    def create(cls, *, value: str | None = None, string_case: StringCase | str | None = None) -> str:
        """
        Create a random valid Spanish DNI. If a specific DNI value is provided via `value`, it is returned after
        validation. Otherwise, a random valid DNI is generated.

        Args:
            value (str | None, optional): Specific DNI value to return. Defaults to None.
            string_case (StringCase | str | None, optional): The case of the DNI letter. Defaults to None (random case).

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If the provided `string_case` is not a StringCase or its string value.

        Returns:
            str: A valid Spanish DNI.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import DniMother

        dni = DniMother.create()
        print(dni)
        # >>> 52714561X
        ```
        """
        if value is not None:
            DniValueObject(value=value, title=cls.__name__)

            return value

        if string_case is None:
            string_case = StringCase(value=choice(seq=tuple(StringCase)))  # noqa: S311

        string_case = StringCaseValueObject(value=string_case, title=cls.__name__, parameter='string_case').value

        number = randint(a=cls._MIN_NUMBER, b=cls._MAX_NUMBER)  # noqa: S311
        letter = cls._DNI_LETTERS[number % 23]

        match string_case:
            case StringCase.LOWERCASE:
                letter = letter.lower()

            case StringCase.UPPERCASE:
                letter = letter.upper()

            case StringCase.MIXEDCASE:
                letter = ''.join(choice(seq=(char.upper(), char.lower())) for char in letter)  # noqa: S311

            case _:  # pragma: no cover
                assert_never(string_case)

        return f'{number:08d}{letter}'

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid DNI value.

        Returns:
            str: Invalid DNI string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import DniMother

        value = DniMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
