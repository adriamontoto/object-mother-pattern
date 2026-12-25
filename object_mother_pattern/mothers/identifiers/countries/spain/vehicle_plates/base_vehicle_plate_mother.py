"""
BaseVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from abc import abstractmethod
from typing import ClassVar, assert_never

from value_object_pattern.usables import StringValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers import StringCase
from object_mother_pattern.mothers._string_case_value_object import StringCaseValueObject
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class BaseVehiclePlateMother(BaseMother[str]):
    """
    BaseVehiclePlateMother class implements the shared behaviour of the Spanish vehicle plate mothers. Each concrete
    plate mother only defines how its upper case plate without separators is generated.
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = StringValueObject
    _CONSONANTS: ClassVar[str] = 'BCDFGHJKLMNPQRSTVWXYZ'

    @classmethod
    @override
    def create(cls, *, value: str | None = None, string_case: StringCase | str | None = None) -> str:
        """
        Create a random valid Spanish vehicle plate. If a specific plate value is provided via `value`, it is returned
        after validation. Otherwise, a random valid plate is generated.

        Args:
            value (str | None, optional): Specific plate value to return. Defaults to None.
            string_case (StringCase | str | None, optional): Case of the plate letters. Defaults to None (random case).

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If the provided `string_case` is not a StringCase or its string value.

        Returns:
            str: A valid Spanish vehicle plate.

        Example:
        ```python
        from object_mother_pattern.mothers import StringCase
        from object_mother_pattern.mothers.identifiers.countries.spain import OrdinaryVehiclePlateMother

        plate = OrdinaryVehiclePlateMother.create(string_case=StringCase.UPPERCASE)
        print(plate)
        # >>> 1234BCD
        ```
        """
        if value is not None:
            cls._VALUE_OBJECT(value=value, title=cls.__name__)

            return value

        if string_case is None:
            string_case = StringCase(value=choice(seq=tuple(StringCase)))  # noqa: S311

        string_case = StringCaseValueObject(value=string_case, title=cls.__name__, parameter='string_case').value

        plate = cls._plate()
        match string_case:
            case StringCase.LOWERCASE:
                plate = plate.lower()

            case StringCase.UPPERCASE:
                plate = plate.upper()

            case StringCase.MIXEDCASE:
                plate = ''.join(choice(seq=(char.upper(), char.lower())) for char in plate)  # noqa: S311

            case _:  # pragma: no cover
                assert_never(string_case)

        return plate

    @classmethod
    @abstractmethod
    def _plate(cls) -> str:
        """
        Create a random valid Spanish vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish vehicle plate in upper case and without separators.
        """

    @classmethod
    def _consonants(cls) -> str:
        """
        Create three random consonants, the letters used by the ordinary (2000-today) plate system.

        Returns:
            str: Three random upper case consonants.
        """
        return StringMother.create(min_length=3, max_length=3, characters=cls._CONSONANTS)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Spanish vehicle plate value.

        Returns:
            str: Invalid Spanish vehicle plate string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import OrdinaryVehiclePlateMother

        value = OrdinaryVehiclePlateMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
