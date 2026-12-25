"""
ConsularCorpsVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import ConsularCorpsVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class ConsularCorpsVehiclePlateMother(BaseVehiclePlateMother):
    """
    ConsularCorpsVehiclePlateMother class is responsible for creating valid Spanish consular corps vehicle plate values.
    The plate consists of the `CC` prefix, one to three digits, and three digits.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import ConsularCorpsVehiclePlateMother

    plate = ConsularCorpsVehiclePlateMother.create()
    print(plate)
    # >>> CC123456
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = ConsularCorpsVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish consular corps vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish consular corps vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=1, max_length=3)
        serial = StringMother.numeric(min_length=3, max_length=3)

        return f'CC{number}{serial}'
