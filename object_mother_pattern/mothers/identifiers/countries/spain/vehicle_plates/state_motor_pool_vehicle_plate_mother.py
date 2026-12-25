"""
StateMotorPoolVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import StateMotorPoolVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class StateMotorPoolVehiclePlateMother(BaseVehiclePlateMother):
    """
    StateMotorPoolVehiclePlateMother class is responsible for creating valid Spanish state motor pool vehicle plate
    values. The plate consists of the `PME` prefix, four digits, and one letter.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import StateMotorPoolVehiclePlateMother

    plate = StateMotorPoolVehiclePlateMother.create()
    print(plate)
    # >>> PME1234A
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = StateMotorPoolVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish state motor pool vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish state motor pool vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=1, max_length=1)

        return f'PME{number}{letters}'
