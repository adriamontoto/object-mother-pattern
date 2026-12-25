"""
BaseVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from abc import abstractmethod
from random import choice
from typing import ClassVar, assert_never

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers import StringCase
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class BaseVehiclePlateMother(BaseMother[str]):
    """
    BaseVehiclePlateMother class implements the shared behaviour of the Spanish vehicle plate mothers. Each concrete
    plate mother only defines how its upper case plate without separators is generated.
    """

    _CONSONANTS: ClassVar[str] = 'BCDFGHJKLMNPQRSTVWXYZ'

    @classmethod
    @override
    def create(cls, *, value: str | None = None, string_case: StringCase | None = None) -> str:
        """
        Create a random valid Spanish vehicle plate. If a specific plate value is provided via `value`, it is returned
        after validation. Otherwise, a random valid plate is generated.

        Args:
            value (str | None, optional): Specific plate value to return. Defaults to None.
            string_case (StringCase | None, optional): Case of the plate letters. Defaults to None (random case).

        Raises:
            TypeError: If the provided `value` is not a string.
            TypeError: If the provided `string_case` is not a StringCase.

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
            if type(value) is not str:
                raise TypeError(f'{cls.__name__} value must be a string.')

            return value

        if string_case is None:
            string_case = StringCase(value=choice(seq=tuple(StringCase)))  # noqa: S311

        if type(string_case) is not StringCase:
            raise TypeError(f'{cls.__name__} string_case must be a StringCase.')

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
        """
        return StringMother.invalid_value()
