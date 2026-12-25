"""
TemporalPrivateIndividualVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import (
    TemporalPrivateIndividualVehiclePlateValueObject,
)

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class TemporalPrivateIndividualVehiclePlateMother(BaseVehiclePlateMother):
    """
    TemporalPrivateIndividualVehiclePlateMother class is responsible for creating valid Spanish temporary private
    individual vehicle plate values. The plate consists of the `T` prefix, four digits, and three consonants.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import TemporalPrivateIndividualVehiclePlateMother

    plate = TemporalPrivateIndividualVehiclePlateMother.create()
    print(plate)
    # >>> T1234BCD
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = TemporalPrivateIndividualVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish temporary private individual vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish temporary private individual vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = cls._consonants()

        return f'T{number}{letters}'
