"""
NavyVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import NavyVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class NavyVehiclePlateMother(BaseVehiclePlateMother):
    """
    NavyVehiclePlateMother class is responsible for creating valid Spanish navy vehicle plate values. The plate consists
    of the `FN` prefix followed by four or five digits.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import NavyVehiclePlateMother

    plate = NavyVehiclePlateMother.create()
    print(plate)
    # >>> FN12345
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = NavyVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish navy vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish navy vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=5)

        return f'FN{number}'
