"""
AirForceVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import AirForceVehiclePlateValueObject

from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class AirForceVehiclePlateMother(BaseVehiclePlateMother):
    """
    AirForceVehiclePlateMother class is responsible for creating valid Spanish air force vehicle plate values. The plate
    consists of the `EA` prefix, four digits, and the `3` or `31` suffix.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import AirForceVehiclePlateMother

    plate = AirForceVehiclePlateMother.create()
    print(plate)
    # >>> EA123431
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = AirForceVehiclePlateValueObject

    _SUFFIXES: ClassVar[tuple[str, ...]] = ('3', '31')

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish air force vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish air force vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        suffix = choice(seq=cls._SUFFIXES)  # noqa: S311

        return f'EA{number}{suffix}'
