"""
HistoricalVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import HistoricalVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class HistoricalVehiclePlateMother(BaseVehiclePlateMother):
    """
    HistoricalVehiclePlateMother class is responsible for creating valid Spanish historical vehicle plate values. The
    plate consists of the `H` prefix, four digits, and three letters.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import HistoricalVehiclePlateMother

    plate = HistoricalVehiclePlateMother.create()
    print(plate)
    # >>> H1234ABC
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = HistoricalVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish historical vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish historical vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=3, max_length=3)

        return f'H{number}{letters}'
