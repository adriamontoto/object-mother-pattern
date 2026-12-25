"""
ProvincialSystemVehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import ClassVar

from value_object_pattern.usables import StringValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import ProvincialSystemVehiclePlateValueObject

from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .base_vehicle_plate_mother import BaseVehiclePlateMother


class ProvincialSystemVehiclePlateMother(BaseVehiclePlateMother):
    """
    ProvincialSystemVehiclePlateMother class is responsible for creating valid Spanish provincial system (1971-2000)
    vehicle plate values. The plate consists of a provincial code, four digits, and one or two letters.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import ProvincialSystemVehiclePlateMother

    plate = ProvincialSystemVehiclePlateMother.create()
    print(plate)
    # >>> M1234AB
    ```
    """

    _VALUE_OBJECT: ClassVar[type[StringValueObject]] = ProvincialSystemVehiclePlateValueObject

    _PROVINCIAL_CODES: ClassVar[tuple[str, ...]] = (
        'A',
        'AB',
        'AL',
        'AV',
        'B',
        'BA',
        'BI',
        'BU',
        'C',
        'CA',
        'CC',
        'CE',
        'CO',
        'CR',
        'CS',
        'CU',
        'GC',
        'GE',
        'GI',
        'GR',
        'GU',
        'H',
        'HU',
        'IB',
        'J',
        'L',
        'LE',
        'LO',
        'LU',
        'M',
        'MA',
        'ML',
        'MU',
        'NA',
        'O',
        'OR',
        'OU',
        'P',
        'PM',
        'PO',
        'S',
        'SA',
        'SE',
        'SG',
        'SO',
        'SS',
        'T',
        'TE',
        'TF',
        'TO',
        'V',
        'VA',
        'VI',
        'Z',
        'ZA',
    )

    @classmethod
    @override
    def _plate(cls) -> str:
        """
        Create a random valid Spanish provincial system (1971-2000) vehicle plate in upper case and without separators.

        Returns:
            str: A valid Spanish provincial system (1971-2000) vehicle plate in upper case and without separators.
        """
        code = choice(seq=cls._PROVINCIAL_CODES)  # noqa: S311
        number = StringMother.numeric(min_length=4, max_length=4)
        letters = StringMother.uppercase(min_length=1, max_length=2)

        return f'{code}{number}{letters}'
