"""
ArmyVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import ArmyVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class ArmyVehiclePlateMother(BaseVehiclePlateMother):
    """
    ArmyVehiclePlateMother class is responsible for creating valid Spanish army vehicle plate values. The plate consists
    of the `ET` prefix followed by five or six digits.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import ArmyVehiclePlateMother

    plate = ArmyVehiclePlateMother.create()
    print(plate)
    # >>> ET123456
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = ArmyVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish army vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish army vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=5, max_length=6)

        return f'ET{number}'
