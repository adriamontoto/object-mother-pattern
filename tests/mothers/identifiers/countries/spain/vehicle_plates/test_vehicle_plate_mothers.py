from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world.europe.spain import VehiclePlateValueObject
from value_object_pattern.usables.identifiers.world.europe.spain.plates import (
    AdministrativeTechnicianVehiclePlateValueObject,
    AirForceVehiclePlateValueObject,
    ArmyVehiclePlateValueObject,
    CanariasPoliceVehiclePlateValueObject,
    CatalanPoliceVehiclePlateValueObject,
    CivilGuardVehiclePlateValueObject,
    ConsularCorpsVehiclePlateValueObject,
    DiplomaticCorpsVehiclePlateValueObject,
    EspecialVehiclePlateValueObject,
    HistoricalVehiclePlateValueObject,
    InternationalOrganizationVehiclePlateValueObject,
    MinistryDevelopmentVehiclePlateValueObject,
    MinistryEnvironmentVehiclePlateValueObject,
    NationalPoliceVehiclePlateValueObject,
    NavyVehiclePlateValueObject,
    OrdinaryTruckVehiclePlateValueObject,
    OrdinaryVehiclePlateValueObject,
    ProvincialSystemVehiclePlateValueObject,
    StateMotorPoolVehiclePlateValueObject,
    TemporalCompanyNotRegisteredVehiclePlateValueObject,
    TemporalCompanyRegisteredVehiclePlateValueObject,
    TemporalPrivateIndividualVehiclePlateValueObject,
    TwoWheelsVehiclePlateValueObject,
)
from value_object_pattern.usables.identifiers.world.europe.spain.plates.utils import get_provincial_plate_codes

from object_mother_pattern.mothers import StringCase, StringMother
from object_mother_pattern.mothers.identifiers.countries.spain import (
    AdministrativeTechnicianVehiclePlateMother,
    AirForceVehiclePlateMother,
    ArmyVehiclePlateMother,
    CanariasPoliceVehiclePlateMother,
    CatalanPoliceVehiclePlateMother,
    CivilGuardVehiclePlateMother,
    ConsularCorpsVehiclePlateMother,
    DiplomaticCorpsVehiclePlateMother,
    EspecialVehiclePlateMother,
    HistoricalVehiclePlateMother,
    InternationalOrganizationVehiclePlateMother,
    MinistryDevelopmentVehiclePlateMother,
    MinistryEnvironmentVehiclePlateMother,
    NationalPoliceVehiclePlateMother,
    NavyVehiclePlateMother,
    OrdinaryTruckVehiclePlateMother,
    OrdinaryVehiclePlateMother,
    ProvincialSystemVehiclePlateMother,
    StateMotorPoolVehiclePlateMother,
    TemporalCompanyNotRegisteredVehiclePlateMother,
    TemporalCompanyRegisteredVehiclePlateMother,
    TemporalPrivateIndividualVehiclePlateMother,
    TwoWheelsVehiclePlateMother,
    VehiclePlateMother,
    VehiclePlateType,
)


@mark.unit_testing
def test_vehicle_plate_mother_create_method_happy_path() -> None:
    value = VehiclePlateMother.create()

    assert type(value) is str
    assert VehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_value() -> None:
    value = VehiclePlateMother.create()

    assert VehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = VehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'VehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        VehiclePlateMother.create(value=value)


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = VehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'VehiclePlateMother value <<<{value}>>> is not a valid Spanish vehicle plate.'),
    ):
        VehiclePlateMother.create(value=value)


@mark.unit_testing
def test_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = VehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert VehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = VehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert VehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = VehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert VehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'VehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        VehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_vehicle_plate_mother_create_method_string_case_string_value() -> None:
    value = VehiclePlateMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_vehicle_plate_mother_create_method_administrative_technician_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ADMINISTRATIVE_TECHNICIAN)

    assert AdministrativeTechnicianVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_air_force_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.AIR_FORCE)

    assert AirForceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_army_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ARMY)

    assert ArmyVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_canarias_police_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.CANARIAS_POLICE)

    assert CanariasPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_catalan_police_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.CATALAN_POLICE)

    assert CatalanPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_civil_guard_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.CIVIL_GUARD)

    assert CivilGuardVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_consular_corps_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.CONSULAR_CORPS)

    assert ConsularCorpsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_diplomatic_corps_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.DIPLOMATIC_CORPS)

    assert DiplomaticCorpsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_especial_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ESPECIAL)

    assert EspecialVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_historical_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.HISTORICAL)

    assert HistoricalVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_international_organization_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.INTERNATIONAL_ORGANIZATION)

    assert InternationalOrganizationVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_ministry_development_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.MINISTRY_DEVELOPMENT)

    assert MinistryDevelopmentVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_ministry_environment_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.MINISTRY_ENVIRONMENT)

    assert MinistryEnvironmentVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_national_police_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.NATIONAL_POLICE)

    assert NationalPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_navy_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.NAVY)

    assert NavyVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_ordinary_truck_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY_TRUCK)

    assert OrdinaryTruckVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_ordinary_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY)

    assert OrdinaryVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_provincial_system_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.PROVINCIAL_SYSTEM)

    assert ProvincialSystemVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_state_motor_pool_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.STATE_MOTOR_POOL)

    assert StateMotorPoolVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_temporal_company_not_registered_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.TEMPORAL_COMPANY_NOT_REGISTERED)

    assert TemporalCompanyNotRegisteredVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_temporal_company_registered_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.TEMPORAL_COMPANY_REGISTERED)

    assert TemporalCompanyRegisteredVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_temporal_private_individual_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.TEMPORAL_PRIVATE_INDIVIDUAL)

    assert TemporalPrivateIndividualVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_two_wheels_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.TWO_WHEELS)

    assert TwoWheelsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_string_plate_type() -> None:
    value = VehiclePlateMother.create(plate_type='ordinary')

    assert OrdinaryVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_plate_type_with_string_case() -> None:
    value = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY, string_case=StringCase.LOWERCASE)

    assert OrdinaryVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_vehicle_plate_mother_create_method_exclude_all_except_one_plate_type() -> None:
    exclude = [plate_type for plate_type in VehiclePlateType if plate_type is not VehiclePlateType.ORDINARY]

    assert OrdinaryVehiclePlateValueObject(value=VehiclePlateMother.create(exclude=exclude)).value


@mark.unit_testing
def test_vehicle_plate_mother_create_method_exclude_all_plate_types() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='VehiclePlateMother exclude must not contain all the values of <<<VehiclePlateType>>>.',
    ):
        VehiclePlateMother.create(exclude=tuple(VehiclePlateType))


@mark.unit_testing
def test_vehicle_plate_mother_create_method_exclude_specific_plate_type() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='VehiclePlateMother plate_type <<<ordinary>>> must not be excluded.',
    ):
        VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY, exclude=(VehiclePlateType.ORDINARY,))


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_plate_type_type() -> None:
    plate_type = VehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'VehiclePlateMother plate_type <<<{plate_type}>>> must be a VehiclePlateType or string. Got <<<{type(plate_type).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        VehiclePlateMother.create(plate_type=plate_type)


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_plate_type_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'VehiclePlateMother plate_type <<<unknown>>> must be one of <<<{[plate_type.value for plate_type in VehiclePlateType]}>>>.'),  # noqa: E501
    ):  # fmt: skip
        VehiclePlateMother.create(plate_type='unknown')


@mark.unit_testing
def test_vehicle_plate_mother_mother_for_plate_type_method_no_match() -> None:
    with assert_raises(
        expected_exception=AssertionError,
        match="Expected code to be unreachable, but got: 'unknown'",
    ):
        VehiclePlateMother._mother_for_plate_type(plate_type='unknown')  # type: ignore[ty:invalid-argument-type]


@mark.unit_testing
def test_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(VehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_vehicle_plate_mother_invalid_value_method() -> None:
    value = VehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_happy_path() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.create()

    assert type(value) is str
    assert AdministrativeTechnicianVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_value() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.create()

    assert AdministrativeTechnicianVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AdministrativeTechnicianVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AdministrativeTechnicianVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'AdministrativeTechnicianVehiclePlateMother value <<<{value}>>> is not a valid Spanish administrative technician plate.'),  # noqa: E501
    ):  # fmt: skip
        AdministrativeTechnicianVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert AdministrativeTechnicianVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert AdministrativeTechnicianVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert AdministrativeTechnicianVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AdministrativeTechnicianVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AdministrativeTechnicianVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(AdministrativeTechnicianVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_administrative_technician_vehicle_plate_mother_invalid_value_method() -> None:
    value = AdministrativeTechnicianVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_happy_path() -> None:
    value = AirForceVehiclePlateMother.create()

    assert type(value) is str
    assert AirForceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_value() -> None:
    value = AirForceVehiclePlateMother.create()

    assert AirForceVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = AirForceVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AirForceVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AirForceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = AirForceVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'AirForceVehiclePlateMother value <<<{value}>>> is not a valid Spanish air force plate.'),
    ):
        AirForceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = AirForceVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert AirForceVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = AirForceVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert AirForceVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = AirForceVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert AirForceVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_air_force_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AirForceVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AirForceVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_air_force_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(AirForceVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_air_force_vehicle_plate_mother_invalid_value_method() -> None:
    value = AirForceVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_happy_path() -> None:
    value = ArmyVehiclePlateMother.create()

    assert type(value) is str
    assert ArmyVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_value() -> None:
    value = ArmyVehiclePlateMother.create()

    assert ArmyVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = ArmyVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ArmyVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ArmyVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = ArmyVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'ArmyVehiclePlateMother value <<<{value}>>> is not a valid Spanish army plate.'),
    ):
        ArmyVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = ArmyVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert ArmyVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = ArmyVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert ArmyVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = ArmyVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert ArmyVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_army_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ArmyVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ArmyVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_army_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(ArmyVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_army_vehicle_plate_mother_invalid_value_method() -> None:
    value = ArmyVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_happy_path() -> None:
    value = CanariasPoliceVehiclePlateMother.create()

    assert type(value) is str
    assert CanariasPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_value() -> None:
    value = CanariasPoliceVehiclePlateMother.create()

    assert CanariasPoliceVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = CanariasPoliceVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CanariasPoliceVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CanariasPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = CanariasPoliceVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CanariasPoliceVehiclePlateMother value <<<{value}>>> is not a valid Spanish Canarias police plate.'),  # noqa: E501
    ):  # fmt: skip
        CanariasPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = CanariasPoliceVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert CanariasPoliceVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = CanariasPoliceVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert CanariasPoliceVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = CanariasPoliceVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert CanariasPoliceVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CanariasPoliceVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CanariasPoliceVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(CanariasPoliceVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_canarias_police_vehicle_plate_mother_invalid_value_method() -> None:
    value = CanariasPoliceVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_happy_path() -> None:
    value = CatalanPoliceVehiclePlateMother.create()

    assert type(value) is str
    assert CatalanPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_value() -> None:
    value = CatalanPoliceVehiclePlateMother.create()

    assert CatalanPoliceVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = CatalanPoliceVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CatalanPoliceVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CatalanPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = CatalanPoliceVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CatalanPoliceVehiclePlateMother value <<<{value}>>> is not a valid Spanish Catalan police plate.'),  # noqa: E501
    ):  # fmt: skip
        CatalanPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = CatalanPoliceVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert CatalanPoliceVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = CatalanPoliceVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert CatalanPoliceVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = CatalanPoliceVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert CatalanPoliceVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CatalanPoliceVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CatalanPoliceVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(CatalanPoliceVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_catalan_police_vehicle_plate_mother_invalid_value_method() -> None:
    value = CatalanPoliceVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_happy_path() -> None:
    value = CivilGuardVehiclePlateMother.create()

    assert type(value) is str
    assert CivilGuardVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_value() -> None:
    value = CivilGuardVehiclePlateMother.create()

    assert CivilGuardVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = CivilGuardVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CivilGuardVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CivilGuardVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = CivilGuardVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'CivilGuardVehiclePlateMother value <<<{value}>>> is not a valid Spanish civil guard plate.'),  # noqa: E501
    ):  # fmt: skip
        CivilGuardVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = CivilGuardVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert CivilGuardVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = CivilGuardVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert CivilGuardVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = CivilGuardVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert CivilGuardVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'CivilGuardVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        CivilGuardVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(CivilGuardVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_civil_guard_vehicle_plate_mother_invalid_value_method() -> None:
    value = CivilGuardVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_happy_path() -> None:
    value = ConsularCorpsVehiclePlateMother.create()

    assert type(value) is str
    assert ConsularCorpsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_value() -> None:
    value = ConsularCorpsVehiclePlateMother.create()

    assert ConsularCorpsVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = ConsularCorpsVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ConsularCorpsVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ConsularCorpsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = ConsularCorpsVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'ConsularCorpsVehiclePlateMother value <<<{value}>>> is not a valid Spanish consular corps plate.'),  # noqa: E501
    ):  # fmt: skip
        ConsularCorpsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = ConsularCorpsVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert ConsularCorpsVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = ConsularCorpsVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert ConsularCorpsVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = ConsularCorpsVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert ConsularCorpsVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ConsularCorpsVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ConsularCorpsVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(ConsularCorpsVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_consular_corps_vehicle_plate_mother_invalid_value_method() -> None:
    value = ConsularCorpsVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_happy_path() -> None:
    value = DiplomaticCorpsVehiclePlateMother.create()

    assert type(value) is str
    assert DiplomaticCorpsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_value() -> None:
    value = DiplomaticCorpsVehiclePlateMother.create()

    assert DiplomaticCorpsVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = DiplomaticCorpsVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DiplomaticCorpsVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DiplomaticCorpsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = DiplomaticCorpsVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DiplomaticCorpsVehiclePlateMother value <<<{value}>>> is not a valid Spanish diplomatic corps plate.'),  # noqa: E501
    ):  # fmt: skip
        DiplomaticCorpsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = DiplomaticCorpsVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert DiplomaticCorpsVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = DiplomaticCorpsVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert DiplomaticCorpsVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = DiplomaticCorpsVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert DiplomaticCorpsVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DiplomaticCorpsVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DiplomaticCorpsVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(DiplomaticCorpsVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_diplomatic_corps_vehicle_plate_mother_invalid_value_method() -> None:
    value = DiplomaticCorpsVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_happy_path() -> None:
    value = EspecialVehiclePlateMother.create()

    assert type(value) is str
    assert EspecialVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_value() -> None:
    value = EspecialVehiclePlateMother.create()

    assert EspecialVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = EspecialVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EspecialVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EspecialVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = EspecialVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'EspecialVehiclePlateMother value <<<{value}>>> is not a valid Spanish especial vehicle plate.'),  # noqa: E501
    ):  # fmt: skip
        EspecialVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = EspecialVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert EspecialVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = EspecialVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert EspecialVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = EspecialVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert EspecialVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_especial_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'EspecialVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        EspecialVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_especial_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(EspecialVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_especial_vehicle_plate_mother_invalid_value_method() -> None:
    value = EspecialVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_happy_path() -> None:
    value = HistoricalVehiclePlateMother.create()

    assert type(value) is str
    assert HistoricalVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_value() -> None:
    value = HistoricalVehiclePlateMother.create()

    assert HistoricalVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = HistoricalVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HistoricalVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HistoricalVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = HistoricalVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HistoricalVehiclePlateMother value <<<{value}>>> is not a valid Spanish historical vehicle plate.'),  # noqa: E501
    ):  # fmt: skip
        HistoricalVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = HistoricalVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert HistoricalVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = HistoricalVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert HistoricalVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = HistoricalVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert HistoricalVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_historical_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HistoricalVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HistoricalVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_historical_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(HistoricalVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_historical_vehicle_plate_mother_invalid_value_method() -> None:
    value = HistoricalVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_happy_path() -> None:
    value = InternationalOrganizationVehiclePlateMother.create()

    assert type(value) is str
    assert InternationalOrganizationVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_value() -> None:
    value = InternationalOrganizationVehiclePlateMother.create()

    assert InternationalOrganizationVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = InternationalOrganizationVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'InternationalOrganizationVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        InternationalOrganizationVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = InternationalOrganizationVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'InternationalOrganizationVehiclePlateMother value <<<{value}>>> is not a valid Spanish international organization plate.'),  # noqa: E501
    ):  # fmt: skip
        InternationalOrganizationVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = InternationalOrganizationVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert InternationalOrganizationVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = InternationalOrganizationVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert InternationalOrganizationVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = InternationalOrganizationVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert InternationalOrganizationVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'InternationalOrganizationVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        InternationalOrganizationVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(InternationalOrganizationVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_international_organization_vehicle_plate_mother_invalid_value_method() -> None:
    value = InternationalOrganizationVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_happy_path() -> None:
    value = MinistryDevelopmentVehiclePlateMother.create()

    assert type(value) is str
    assert MinistryDevelopmentVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_value() -> None:
    value = MinistryDevelopmentVehiclePlateMother.create()

    assert MinistryDevelopmentVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = MinistryDevelopmentVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MinistryDevelopmentVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MinistryDevelopmentVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = MinistryDevelopmentVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'MinistryDevelopmentVehiclePlateMother value <<<{value}>>> is not a valid Spanish ministry of development plate.'),  # noqa: E501
    ):  # fmt: skip
        MinistryDevelopmentVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = MinistryDevelopmentVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert MinistryDevelopmentVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = MinistryDevelopmentVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert MinistryDevelopmentVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = MinistryDevelopmentVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert MinistryDevelopmentVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MinistryDevelopmentVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MinistryDevelopmentVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(MinistryDevelopmentVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_ministry_development_vehicle_plate_mother_invalid_value_method() -> None:
    value = MinistryDevelopmentVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_happy_path() -> None:
    value = MinistryEnvironmentVehiclePlateMother.create()

    assert type(value) is str
    assert MinistryEnvironmentVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_value() -> None:
    value = MinistryEnvironmentVehiclePlateMother.create()

    assert MinistryEnvironmentVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = MinistryEnvironmentVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MinistryEnvironmentVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MinistryEnvironmentVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = MinistryEnvironmentVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'MinistryEnvironmentVehiclePlateMother value <<<{value}>>> is not a valid Spanish ministry of environment plate.'),  # noqa: E501
    ):  # fmt: skip
        MinistryEnvironmentVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = MinistryEnvironmentVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert MinistryEnvironmentVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = MinistryEnvironmentVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert MinistryEnvironmentVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = MinistryEnvironmentVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert MinistryEnvironmentVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'MinistryEnvironmentVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        MinistryEnvironmentVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(MinistryEnvironmentVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_ministry_environment_vehicle_plate_mother_invalid_value_method() -> None:
    value = MinistryEnvironmentVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_happy_path() -> None:
    value = NationalPoliceVehiclePlateMother.create()

    assert type(value) is str
    assert NationalPoliceVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_value() -> None:
    value = NationalPoliceVehiclePlateMother.create()

    assert NationalPoliceVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = NationalPoliceVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NationalPoliceVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NationalPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = NationalPoliceVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'NationalPoliceVehiclePlateMother value <<<{value}>>> is not a valid Spanish national police plate.'),  # noqa: E501
    ):  # fmt: skip
        NationalPoliceVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = NationalPoliceVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert NationalPoliceVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = NationalPoliceVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert NationalPoliceVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = NationalPoliceVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert NationalPoliceVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_national_police_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NationalPoliceVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NationalPoliceVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_national_police_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(NationalPoliceVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_national_police_vehicle_plate_mother_invalid_value_method() -> None:
    value = NationalPoliceVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_happy_path() -> None:
    value = NavyVehiclePlateMother.create()

    assert type(value) is str
    assert NavyVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_value() -> None:
    value = NavyVehiclePlateMother.create()

    assert NavyVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = NavyVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NavyVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NavyVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = NavyVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'NavyVehiclePlateMother value <<<{value}>>> is not a valid Spanish navy plate.'),
    ):
        NavyVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = NavyVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert NavyVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = NavyVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert NavyVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = NavyVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert NavyVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_navy_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'NavyVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        NavyVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_navy_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(NavyVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_navy_vehicle_plate_mother_invalid_value_method() -> None:
    value = NavyVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_happy_path() -> None:
    value = OrdinaryTruckVehiclePlateMother.create()

    assert type(value) is str
    assert OrdinaryTruckVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_value() -> None:
    value = OrdinaryTruckVehiclePlateMother.create()

    assert OrdinaryTruckVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = OrdinaryTruckVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'OrdinaryTruckVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        OrdinaryTruckVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = OrdinaryTruckVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'OrdinaryTruckVehiclePlateMother value <<<{value}>>> is not a valid Spanish ordinary truck plate.'),  # noqa: E501
    ):  # fmt: skip
        OrdinaryTruckVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = OrdinaryTruckVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert OrdinaryTruckVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = OrdinaryTruckVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert OrdinaryTruckVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = OrdinaryTruckVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert OrdinaryTruckVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'OrdinaryTruckVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        OrdinaryTruckVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(OrdinaryTruckVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_ordinary_truck_vehicle_plate_mother_invalid_value_method() -> None:
    value = OrdinaryTruckVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_happy_path() -> None:
    value = OrdinaryVehiclePlateMother.create()

    assert type(value) is str
    assert OrdinaryVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_value() -> None:
    value = OrdinaryVehiclePlateMother.create()

    assert OrdinaryVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = OrdinaryVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'OrdinaryVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        OrdinaryVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = OrdinaryVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'OrdinaryVehiclePlateMother value <<<{value}>>> is not a valid Spanish ordinary plate.'),
    ):
        OrdinaryVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = OrdinaryVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert OrdinaryVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = OrdinaryVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert OrdinaryVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = OrdinaryVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert OrdinaryVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'OrdinaryVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        OrdinaryVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_create_method_string_case_string_value() -> None:
    value = OrdinaryVehiclePlateMother.create(string_case='uppercase')

    assert value == value.upper()


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(OrdinaryVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_ordinary_vehicle_plate_mother_invalid_value_method() -> None:
    value = OrdinaryVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_happy_path() -> None:
    value = ProvincialSystemVehiclePlateMother.create()

    assert type(value) is str
    assert ProvincialSystemVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_value() -> None:
    value = ProvincialSystemVehiclePlateMother.create()

    assert ProvincialSystemVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = ProvincialSystemVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ProvincialSystemVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ProvincialSystemVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = ProvincialSystemVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'ProvincialSystemVehiclePlateMother value <<<{value}>>> is not a valid Spanish provincial system plate.'),  # noqa: E501
    ):  # fmt: skip
        ProvincialSystemVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = ProvincialSystemVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert ProvincialSystemVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = ProvincialSystemVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert ProvincialSystemVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = ProvincialSystemVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert ProvincialSystemVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'ProvincialSystemVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        ProvincialSystemVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(ProvincialSystemVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_invalid_value_method() -> None:
    value = ProvincialSystemVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_provincial_system_vehicle_plate_mother_create_method_provincial_codes_match_value_object() -> None:
    assert set(ProvincialSystemVehiclePlateMother._PROVINCIAL_CODES) == set(get_provincial_plate_codes())


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_happy_path() -> None:
    value = StateMotorPoolVehiclePlateMother.create()

    assert type(value) is str
    assert StateMotorPoolVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_value() -> None:
    value = StateMotorPoolVehiclePlateMother.create()

    assert StateMotorPoolVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = StateMotorPoolVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StateMotorPoolVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StateMotorPoolVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = StateMotorPoolVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'StateMotorPoolVehiclePlateMother value <<<{value}>>> is not a valid Spanish state motor pool plate.'),  # noqa: E501
    ):  # fmt: skip
        StateMotorPoolVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = StateMotorPoolVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert StateMotorPoolVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = StateMotorPoolVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert StateMotorPoolVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = StateMotorPoolVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert StateMotorPoolVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'StateMotorPoolVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        StateMotorPoolVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(StateMotorPoolVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_state_motor_pool_vehicle_plate_mother_invalid_value_method() -> None:
    value = StateMotorPoolVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_happy_path() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.create()

    assert type(value) is str
    assert TemporalCompanyNotRegisteredVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_value() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.create()

    assert TemporalCompanyNotRegisteredVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalCompanyNotRegisteredVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalCompanyNotRegisteredVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=rf'(?:TemporalcompanyNotRegisteredVehiclePlateValueObject|TemporalCompanyNotRegisteredVehiclePlateMother) value <<<{escape(pattern=value)}>>> is not a valid Spanish temporal company not registered plate\.',  # noqa: E501
    ):
        TemporalCompanyNotRegisteredVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert TemporalCompanyNotRegisteredVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert TemporalCompanyNotRegisteredVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert TemporalCompanyNotRegisteredVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalCompanyNotRegisteredVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalCompanyNotRegisteredVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(TemporalCompanyNotRegisteredVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_temporal_company_not_registered_vehicle_plate_mother_invalid_value_method() -> None:
    value = TemporalCompanyNotRegisteredVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_happy_path() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.create()

    assert type(value) is str
    assert TemporalCompanyRegisteredVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_value() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.create()

    assert TemporalCompanyRegisteredVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalCompanyRegisteredVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalCompanyRegisteredVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TemporalCompanyRegisteredVehiclePlateMother value <<<{value}>>> is not a valid Spanish temporal company registered plate.'),  # noqa: E501
    ):  # fmt: skip
        TemporalCompanyRegisteredVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert TemporalCompanyRegisteredVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert TemporalCompanyRegisteredVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert TemporalCompanyRegisteredVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalCompanyRegisteredVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalCompanyRegisteredVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(TemporalCompanyRegisteredVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_temporal_company_registered_vehicle_plate_mother_invalid_value_method() -> None:
    value = TemporalCompanyRegisteredVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_happy_path() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.create()

    assert type(value) is str
    assert TemporalPrivateIndividualVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_value() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.create()

    assert TemporalPrivateIndividualVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalPrivateIndividualVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalPrivateIndividualVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TemporalPrivateIndividualVehiclePlateMother value <<<{value}>>> is not a valid Spanish temporal private individual plate.'),  # noqa: E501
    ):  # fmt: skip
        TemporalPrivateIndividualVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert TemporalPrivateIndividualVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert TemporalPrivateIndividualVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert TemporalPrivateIndividualVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TemporalPrivateIndividualVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TemporalPrivateIndividualVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(TemporalPrivateIndividualVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_temporal_private_individual_vehicle_plate_mother_invalid_value_method() -> None:
    value = TemporalPrivateIndividualVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_happy_path() -> None:
    value = TwoWheelsVehiclePlateMother.create()

    assert type(value) is str
    assert TwoWheelsVehiclePlateValueObject(value=value).value


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_value() -> None:
    value = TwoWheelsVehiclePlateMother.create()

    assert TwoWheelsVehiclePlateMother.create(value=value) == value


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_invalid_value_type() -> None:
    value = TwoWheelsVehiclePlateMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TwoWheelsVehiclePlateMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TwoWheelsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_invalid_value_format() -> None:
    value = TwoWheelsVehiclePlateMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'TwoWheelsVehiclePlateMother value <<<{value}>>> is not a valid Spanish two-wheeled vehicle plate.'),  # noqa: E501
    ):  # fmt: skip
        TwoWheelsVehiclePlateMother.create(value=value)


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_lowercase_case() -> None:
    value = TwoWheelsVehiclePlateMother.create(string_case=StringCase.LOWERCASE)

    assert TwoWheelsVehiclePlateValueObject(value=value).value
    assert value == value.lower()


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_uppercase_case() -> None:
    value = TwoWheelsVehiclePlateMother.create(string_case=StringCase.UPPERCASE)

    assert TwoWheelsVehiclePlateValueObject(value=value).value
    assert value == value.upper()


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_mixed_case() -> None:
    value = TwoWheelsVehiclePlateMother.create(string_case=StringCase.MIXEDCASE)

    assert TwoWheelsVehiclePlateValueObject(value=value).value
    assert value.isalnum()


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_create_method_invalid_case() -> None:
    string_case = StringMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TwoWheelsVehiclePlateMother string_case <<<{string_case}>>> must be from the enumeration <<<StringCase>>>. Got <<<{type(string_case).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TwoWheelsVehiclePlateMother.create(string_case=string_case)


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(TwoWheelsVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_invalid_value_method() -> None:
    value = TwoWheelsVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
