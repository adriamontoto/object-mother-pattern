"""
TwoWheelsVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import TwoWheelsVehiclePlateValueObject

from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class TwoWheelsVehiclePlateMother(BaseVehiclePlateMother):
    """
    TwoWheelsVehiclePlateMother class is responsible for creating valid Spanish two wheels vehicle plate values. The
    plate consists of the `C` prefix, four digits, and three letters.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import TwoWheelsVehiclePlateMother

    plate = TwoWheelsVehiclePlateMother.create()
    print(plate)
    # >>> C1234BBB
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = TwoWheelsVehiclePlateValueObject

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish two wheels vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish two wheels vehicle plate in upper case and without separators.
        """
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=3, max_length=3)

        return f'C{number}{letters}'
