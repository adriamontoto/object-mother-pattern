"""
VehiclePlateMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from typing import Iterable, assert_never

from value_object_pattern.usables.identifiers.world.europe.spain import VehiclePlateValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice
from object_mother_pattern.mothers import StringCase
from object_mother_pattern.mothers._string_case_value_object import StringCaseValueObject
from object_mother_pattern.mothers.primitives.string_mother import StringMother

from .administrative_technician_vehicle_plate_mother import AdministrativeTechnicianVehiclePlateMother
from .air_force_vehicle_plate_mother import AirForceVehiclePlateMother
from .army_vehicle_plate_mother import ArmyVehiclePlateMother
from .base_vehicle_plate_mother import BaseVehiclePlateMother
from .canarias_police_vehicle_plate_mother import CanariasPoliceVehiclePlateMother
from .catalan_police_vehicle_plate_mother import CatalanPoliceVehiclePlateMother
from .civil_guard_vehicle_plate_mother import CivilGuardVehiclePlateMother
from .consular_corps_vehicle_plate_mother import ConsularCorpsVehiclePlateMother
from .diplomatic_corps_vehicle_plate_mother import DiplomaticCorpsVehiclePlateMother
from .especial_vehicle_plate_mother import EspecialVehiclePlateMother
from .historical_vehicle_plate_mother import HistoricalVehiclePlateMother
from .international_organization_vehicle_plate_mother import InternationalOrganizationVehiclePlateMother
from .ministry_development_vehicle_plate_mother import MinistryDevelopmentVehiclePlateMother
from .ministry_environment_vehicle_plate_mother import MinistryEnvironmentVehiclePlateMother
from .national_police_vehicle_plate_mother import NationalPoliceVehiclePlateMother
from .navy_vehicle_plate_mother import NavyVehiclePlateMother
from .ordinary_truck_vehicle_plate_mother import OrdinaryTruckVehiclePlateMother
from .ordinary_vehicle_plate_mother import OrdinaryVehiclePlateMother
from .provincial_system_vehicle_plate_mother import ProvincialSystemVehiclePlateMother
from .state_motor_pool_vehicle_plate_mother import StateMotorPoolVehiclePlateMother
from .temporal_company_not_registered_vehicle_plate_mother import TemporalCompanyNotRegisteredVehiclePlateMother
from .temporal_company_registered_vehicle_plate_mother import TemporalCompanyRegisteredVehiclePlateMother
from .temporal_private_individual_vehicle_plate_mother import TemporalPrivateIndividualVehiclePlateMother
from .two_wheels_vehicle_plate_mother import TwoWheelsVehiclePlateMother
from .vehicle_plate_type import VehiclePlateType


class VehiclePlateMother(BaseMother[str]):
    """
    VehiclePlateMother class is responsible for creating valid Spanish vehicle plate values of any of the supported
    plate formats.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import VehiclePlateMother

    plate = VehiclePlateMother.create()
    print(plate)
    # >>> 1234BCD
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: str | None = None,
        plate_type: VehiclePlateType | str | None = None,
        exclude: Iterable[VehiclePlateType | str] | None = None,
        string_case: StringCase | str | None = None,
    ) -> str:
        """
        Create a random valid Spanish vehicle plate. If a specific plate value is provided via `value`, it is returned
        after validation. Otherwise, a random valid plate is generated.

        Args:
            value (str | None, optional): Specific plate value to return. Defaults to None.
            plate_type (VehiclePlateType | str | None, optional): Type of the plate. Defaults to None (random type).
            exclude (Iterable[VehiclePlateType | str] | None, optional): Plate types to skip when picking randomly.
            Defaults to None.
            string_case (StringCase | str | None, optional): Case of the plate letters. Defaults to None (random case).

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If the provided `string_case` is not a StringCase or its string value.
            TypeError: If `plate_type` or an item of `exclude` is not a VehiclePlateType or string.
            ValueError: If `plate_type` or an item of `exclude` is not a supported plate type.
            ValueError: If `plate_type` is also in `exclude`.
            ValueError: If `exclude` contains all the plate types.

        Returns:
            str: A valid Spanish vehicle plate.

        Example:
        ```python
        from object_mother_pattern.mothers import StringCase
        from object_mother_pattern.mothers.identifiers.countries.spain import VehiclePlateMother, VehiclePlateType

        plate = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY, string_case=StringCase.UPPERCASE)
        print(plate)
        # >>> 1234BCD
        ```
        """
        if value is not None:
            VehiclePlateValueObject(value=value, title=cls.__name__)

            return value

        if string_case is not None:
            string_case = StringCaseValueObject(value=string_case, title=cls.__name__, parameter='string_case').value

        available = cls._filtered_plate_types(exclude=exclude)

        if plate_type is None:
            plate_type_to_use = choice(seq=available)  # noqa: S311
        else:
            plate_type_to_use = cls._coerce_plate_type(value=plate_type)
            if plate_type_to_use not in available:
                raise ValueError(f'{cls.__name__} plate_type <<<{plate_type_to_use.value}>>> must not be excluded.')

        return cls._mother_for_plate_type(plate_type=plate_type_to_use).create(string_case=string_case)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid Spanish vehicle plate value.

        Returns:
            str: Invalid Spanish vehicle plate string.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers.countries.spain import VehiclePlateMother

        value = VehiclePlateMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _filtered_plate_types(
        cls,
        *,
        exclude: Iterable[VehiclePlateType | str] | None,
    ) -> tuple[VehiclePlateType, ...]:
        """
        Get the plate types that are not excluded.

        Args:
            exclude (Iterable[VehiclePlateType | str] | None): Plate types to exclude.

        Raises:
            TypeError: If an item of `exclude` is not a VehiclePlateType or string.
            ValueError: If an item of `exclude` is not a supported plate type.
            ValueError: If `exclude` contains all the plate types.

        Returns:
            tuple[VehiclePlateType, ...]: The remaining plate types.
        """
        plate_types = tuple(VehiclePlateType)
        if exclude is None:
            return plate_types

        excluded = {cls._coerce_plate_type(value=item) for item in exclude}
        remaining = tuple(plate_type for plate_type in plate_types if plate_type not in excluded)
        if not remaining:
            raise ValueError(f'{cls.__name__} exclude must not contain all the values of <<<VehiclePlateType>>>.')

        return remaining

    @staticmethod
    def _coerce_plate_type(*, value: VehiclePlateType | str) -> VehiclePlateType:
        """
        Convert a plate type or its string value to a VehiclePlateType.

        Args:
            value (VehiclePlateType | str): Plate type to convert.

        Raises:
            TypeError: If `value` is not a VehiclePlateType or string.
            ValueError: If `value` is not a supported plate type.

        Returns:
            VehiclePlateType: The plate type.
        """
        if isinstance(value, VehiclePlateType):
            return value

        if type(value) is not str:
            raise TypeError(f'VehiclePlateMother plate_type <<<{value}>>> must be a VehiclePlateType or string. Got <<<{type(value).__name__}>>> type.')  # noqa: E501  # fmt: skip

        try:
            return VehiclePlateType(value.lower())

        except ValueError as exc:
            raise ValueError(f'VehiclePlateMother plate_type <<<{value}>>> must be one of <<<{[t.value for t in VehiclePlateType]}>>>.') from exc  # noqa: E501  # fmt: skip

    @staticmethod
    def _mother_for_plate_type(*, plate_type: VehiclePlateType) -> type[BaseVehiclePlateMother]:  # noqa: C901
        """
        Get the mother that generates the plate type.

        Args:
            plate_type (VehiclePlateType): Plate type to generate.

        Returns:
            type[BaseVehiclePlateMother]: The mother of the plate type.
        """
        match plate_type:
            case VehiclePlateType.ADMINISTRATIVE_TECHNICIAN:
                return AdministrativeTechnicianVehiclePlateMother

            case VehiclePlateType.AIR_FORCE:
                return AirForceVehiclePlateMother

            case VehiclePlateType.ARMY:
                return ArmyVehiclePlateMother

            case VehiclePlateType.CANARIAS_POLICE:
                return CanariasPoliceVehiclePlateMother

            case VehiclePlateType.CATALAN_POLICE:
                return CatalanPoliceVehiclePlateMother

            case VehiclePlateType.CIVIL_GUARD:
                return CivilGuardVehiclePlateMother

            case VehiclePlateType.CONSULAR_CORPS:
                return ConsularCorpsVehiclePlateMother

            case VehiclePlateType.DIPLOMATIC_CORPS:
                return DiplomaticCorpsVehiclePlateMother

            case VehiclePlateType.ESPECIAL:
                return EspecialVehiclePlateMother

            case VehiclePlateType.HISTORICAL:
                return HistoricalVehiclePlateMother

            case VehiclePlateType.INTERNATIONAL_ORGANIZATION:
                return InternationalOrganizationVehiclePlateMother

            case VehiclePlateType.MINISTRY_DEVELOPMENT:
                return MinistryDevelopmentVehiclePlateMother

            case VehiclePlateType.MINISTRY_ENVIRONMENT:
                return MinistryEnvironmentVehiclePlateMother

            case VehiclePlateType.NATIONAL_POLICE:
                return NationalPoliceVehiclePlateMother

            case VehiclePlateType.NAVY:
                return NavyVehiclePlateMother

            case VehiclePlateType.ORDINARY_TRUCK:
                return OrdinaryTruckVehiclePlateMother

            case VehiclePlateType.ORDINARY:
                return OrdinaryVehiclePlateMother

            case VehiclePlateType.PROVINCIAL_SYSTEM:
                return ProvincialSystemVehiclePlateMother

            case VehiclePlateType.STATE_MOTOR_POOL:
                return StateMotorPoolVehiclePlateMother

            case VehiclePlateType.TEMPORAL_COMPANY_NOT_REGISTERED:
                return TemporalCompanyNotRegisteredVehiclePlateMother

            case VehiclePlateType.TEMPORAL_COMPANY_REGISTERED:
                return TemporalCompanyRegisteredVehiclePlateMother

            case VehiclePlateType.TEMPORAL_PRIVATE_INDIVIDUAL:
                return TemporalPrivateIndividualVehiclePlateMother

            case VehiclePlateType.TWO_WHEELS:
                return TwoWheelsVehiclePlateMother

            case _:
                assert_never(plate_type)
