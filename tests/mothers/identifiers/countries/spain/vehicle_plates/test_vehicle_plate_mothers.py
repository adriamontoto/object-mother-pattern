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
    with assert_raises(
        expected_exception=TypeError,
        match='VehiclePlateMother value must be a string.',
    ):
        VehiclePlateMother.create(value=VehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='VehiclePlateMother string_case must be a StringCase.',
    ):
        VehiclePlateMother.create(string_case=StringMother.invalid_type())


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
        match='VehiclePlateMother cannot exclude all plate types.',
    ):
        VehiclePlateMother.create(exclude=tuple(VehiclePlateType))


@mark.unit_testing
def test_vehicle_plate_mother_create_method_exclude_specific_plate_type() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match='VehiclePlateMother plate_type is excluded.',
    ):
        VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY, exclude=(VehiclePlateType.ORDINARY,))


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_plate_type_type() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match='VehiclePlateMother plate_type must be a VehiclePlateType or string.',
    ):
        VehiclePlateMother.create(plate_type=VehiclePlateMother.invalid_type())


@mark.unit_testing
def test_vehicle_plate_mother_create_method_invalid_plate_type_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(
            pattern=f'VehiclePlateMother plate_type must be one of {[plate_type.value for plate_type in VehiclePlateType]}.'  # noqa: E501
        ),
    ):
        VehiclePlateMother.create(plate_type='unknown')


@mark.unit_testing
def test_vehicle_plate_mother_mother_for_plate_type_method_no_match() -> None:
    with assert_raises(
        expected_exception=AssertionError,
        match="Expected code to be unreachable, but got: 'unknown'",
    ):
        VehiclePlateMother._mother_for_plate_type(plate_type='unknown')  # type: ignore[arg-type]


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
    with assert_raises(
        expected_exception=TypeError,
        match='AdministrativeTechnicianVehiclePlateMother value must be a string.',
    ):
        AdministrativeTechnicianVehiclePlateMother.create(
            value=AdministrativeTechnicianVehiclePlateMother.invalid_type()
        )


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
    with assert_raises(
        expected_exception=TypeError,
        match='AdministrativeTechnicianVehiclePlateMother string_case must be a StringCase.',
    ):
        AdministrativeTechnicianVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='AirForceVehiclePlateMother value must be a string.',
    ):
        AirForceVehiclePlateMother.create(value=AirForceVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='AirForceVehiclePlateMother string_case must be a StringCase.',
    ):
        AirForceVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ArmyVehiclePlateMother value must be a string.',
    ):
        ArmyVehiclePlateMother.create(value=ArmyVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ArmyVehiclePlateMother string_case must be a StringCase.',
    ):
        ArmyVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CanariasPoliceVehiclePlateMother value must be a string.',
    ):
        CanariasPoliceVehiclePlateMother.create(value=CanariasPoliceVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CanariasPoliceVehiclePlateMother string_case must be a StringCase.',
    ):
        CanariasPoliceVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CatalanPoliceVehiclePlateMother value must be a string.',
    ):
        CatalanPoliceVehiclePlateMother.create(value=CatalanPoliceVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CatalanPoliceVehiclePlateMother string_case must be a StringCase.',
    ):
        CatalanPoliceVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CivilGuardVehiclePlateMother value must be a string.',
    ):
        CivilGuardVehiclePlateMother.create(value=CivilGuardVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='CivilGuardVehiclePlateMother string_case must be a StringCase.',
    ):
        CivilGuardVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ConsularCorpsVehiclePlateMother value must be a string.',
    ):
        ConsularCorpsVehiclePlateMother.create(value=ConsularCorpsVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ConsularCorpsVehiclePlateMother string_case must be a StringCase.',
    ):
        ConsularCorpsVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='DiplomaticCorpsVehiclePlateMother value must be a string.',
    ):
        DiplomaticCorpsVehiclePlateMother.create(value=DiplomaticCorpsVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='DiplomaticCorpsVehiclePlateMother string_case must be a StringCase.',
    ):
        DiplomaticCorpsVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='EspecialVehiclePlateMother value must be a string.',
    ):
        EspecialVehiclePlateMother.create(value=EspecialVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='EspecialVehiclePlateMother string_case must be a StringCase.',
    ):
        EspecialVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='HistoricalVehiclePlateMother value must be a string.',
    ):
        HistoricalVehiclePlateMother.create(value=HistoricalVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='HistoricalVehiclePlateMother string_case must be a StringCase.',
    ):
        HistoricalVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='InternationalOrganizationVehiclePlateMother value must be a string.',
    ):
        InternationalOrganizationVehiclePlateMother.create(
            value=InternationalOrganizationVehiclePlateMother.invalid_type()
        )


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
    with assert_raises(
        expected_exception=TypeError,
        match='InternationalOrganizationVehiclePlateMother string_case must be a StringCase.',
    ):
        InternationalOrganizationVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='MinistryDevelopmentVehiclePlateMother value must be a string.',
    ):
        MinistryDevelopmentVehiclePlateMother.create(value=MinistryDevelopmentVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='MinistryDevelopmentVehiclePlateMother string_case must be a StringCase.',
    ):
        MinistryDevelopmentVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='MinistryEnvironmentVehiclePlateMother value must be a string.',
    ):
        MinistryEnvironmentVehiclePlateMother.create(value=MinistryEnvironmentVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='MinistryEnvironmentVehiclePlateMother string_case must be a StringCase.',
    ):
        MinistryEnvironmentVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='NationalPoliceVehiclePlateMother value must be a string.',
    ):
        NationalPoliceVehiclePlateMother.create(value=NationalPoliceVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='NationalPoliceVehiclePlateMother string_case must be a StringCase.',
    ):
        NationalPoliceVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='NavyVehiclePlateMother value must be a string.',
    ):
        NavyVehiclePlateMother.create(value=NavyVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='NavyVehiclePlateMother string_case must be a StringCase.',
    ):
        NavyVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='OrdinaryTruckVehiclePlateMother value must be a string.',
    ):
        OrdinaryTruckVehiclePlateMother.create(value=OrdinaryTruckVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='OrdinaryTruckVehiclePlateMother string_case must be a StringCase.',
    ):
        OrdinaryTruckVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='OrdinaryVehiclePlateMother value must be a string.',
    ):
        OrdinaryVehiclePlateMother.create(value=OrdinaryVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='OrdinaryVehiclePlateMother string_case must be a StringCase.',
    ):
        OrdinaryVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ProvincialSystemVehiclePlateMother value must be a string.',
    ):
        ProvincialSystemVehiclePlateMother.create(value=ProvincialSystemVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='ProvincialSystemVehiclePlateMother string_case must be a StringCase.',
    ):
        ProvincialSystemVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='StateMotorPoolVehiclePlateMother value must be a string.',
    ):
        StateMotorPoolVehiclePlateMother.create(value=StateMotorPoolVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='StateMotorPoolVehiclePlateMother string_case must be a StringCase.',
    ):
        StateMotorPoolVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalCompanyNotRegisteredVehiclePlateMother value must be a string.',
    ):
        TemporalCompanyNotRegisteredVehiclePlateMother.create(
            value=TemporalCompanyNotRegisteredVehiclePlateMother.invalid_type()
        )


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalCompanyNotRegisteredVehiclePlateMother string_case must be a StringCase.',
    ):
        TemporalCompanyNotRegisteredVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalCompanyRegisteredVehiclePlateMother value must be a string.',
    ):
        TemporalCompanyRegisteredVehiclePlateMother.create(
            value=TemporalCompanyRegisteredVehiclePlateMother.invalid_type()
        )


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalCompanyRegisteredVehiclePlateMother string_case must be a StringCase.',
    ):
        TemporalCompanyRegisteredVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalPrivateIndividualVehiclePlateMother value must be a string.',
    ):
        TemporalPrivateIndividualVehiclePlateMother.create(
            value=TemporalPrivateIndividualVehiclePlateMother.invalid_type()
        )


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
    with assert_raises(
        expected_exception=TypeError,
        match='TemporalPrivateIndividualVehiclePlateMother string_case must be a StringCase.',
    ):
        TemporalPrivateIndividualVehiclePlateMother.create(string_case=StringMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='TwoWheelsVehiclePlateMother value must be a string.',
    ):
        TwoWheelsVehiclePlateMother.create(value=TwoWheelsVehiclePlateMother.invalid_type())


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
    with assert_raises(
        expected_exception=TypeError,
        match='TwoWheelsVehiclePlateMother string_case must be a StringCase.',
    ):
        TwoWheelsVehiclePlateMother.create(string_case=StringMother.invalid_type())


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_invalid_type_method() -> None:
    assert type(TwoWheelsVehiclePlateMother.invalid_type()) is not str


@mark.unit_testing
def test_two_wheels_vehicle_plate_mother_invalid_value_method() -> None:
    value = TwoWheelsVehiclePlateMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
