"""
CanariasPoliceVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import CanariasPoliceVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class CanariasPoliceVehiclePlateMother(BaseVehiclePlateMother):
    """
    CanariasPoliceVehiclePlateMother class is responsible for creating valid Spanish Canarias police vehicle plate
    values. The plate consists of the `CGPC` prefix followed by four digits.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import CanariasPoliceVehiclePlateMother

    plate = CanariasPoliceVehiclePlateMother.create()
    print(plate)
    # >>> CGPC1234
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = CanariasPoliceVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish Canarias police vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish Canarias police vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)

        return f'CGPC{number}'
