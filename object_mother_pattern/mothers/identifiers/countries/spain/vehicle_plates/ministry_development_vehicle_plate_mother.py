"""
MinistryDevelopmentVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import (
    MinistryDevelopmentVehiclePlateValueObject,
)

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class MinistryDevelopmentVehiclePlateMother(BaseVehiclePlateMother):
    """
    MinistryDevelopmentVehiclePlateMother class is responsible for creating valid Spanish ministry of development
    vehicle plate values. The plate consists of the `MMA` prefix, five digits, and one letter.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import MinistryDevelopmentVehiclePlateMother

    plate = MinistryDevelopmentVehiclePlateMother.create()
    print(plate)
    # >>> MMA12345A
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = MinistryDevelopmentVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish ministry of development vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish ministry of development vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=5, max_length=5)
        letters = StringMother.uppercase(min_length=1, max_length=1)

        return f'MMA{number}{letters}'
