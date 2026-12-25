"""
NationalPoliceVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import NationalPoliceVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class NationalPoliceVehiclePlateMother(BaseVehiclePlateMother):
    """
    NationalPoliceVehiclePlateMother class is responsible for creating valid Spanish national police vehicle plate
    values. The plate consists of the `CNP` prefix, four digits, and two letters.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import NationalPoliceVehiclePlateMother

    plate = NationalPoliceVehiclePlateMother.create()
    print(plate)
    # >>> CNP1234AA
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = NationalPoliceVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish national police vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish national police vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=2, max_length=2)

        return f'CNP{number}{letters}'
