"""
OrdinaryVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import OrdinaryVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class OrdinaryVehiclePlateMother(BaseVehiclePlateMother):
    """
    OrdinaryVehiclePlateMother class is responsible for creating valid Spanish ordinary (2000-today) vehicle plate
    values. The plate consists of four digits followed by three consonants.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import OrdinaryVehiclePlateMother

    plate = OrdinaryVehiclePlateMother.create()
    print(plate)
    # >>> 1234BCD
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = OrdinaryVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish ordinary (2000-today) vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish ordinary (2000-today) vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = cls._consonants()

        return f'{number}{letters}'
