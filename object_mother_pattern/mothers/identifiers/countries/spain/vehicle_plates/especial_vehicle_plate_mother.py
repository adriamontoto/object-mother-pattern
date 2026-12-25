"""
EspecialVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import EspecialVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class EspecialVehiclePlateMother(BaseVehiclePlateMother):
    """
    EspecialVehiclePlateMother class is responsible for creating valid Spanish special vehicle plate values. The plate
    consists of the `E` prefix, four digits, and three letters.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import EspecialVehiclePlateMother

    plate = EspecialVehiclePlateMother.create()
    print(plate)
    # >>> E1234ABC
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = EspecialVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish special vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish special vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=3, max_length=3)

        return f'E{number}{letters}'
