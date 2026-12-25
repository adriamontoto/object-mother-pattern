# Identifier Mothers

Identifier mothers generate UUIDs, country/world identifiers, Spanish document identifiers, phone numbers, and vehicle plates for tests.

## UUIDs

```python
from object_mother_pattern.mothers.identifiers.uuid import StringUuidV4Mother, UuidV4Mother
```

| Family | Mothers |
| --- | --- |
| Any supported UUID | `UuidMother`, `StringUuidMother` |
| Versioned UUID objects | `UuidV1Mother`, `UuidV3Mother`, `UuidV4Mother`, `UuidV5Mother`, `UuidV6Mother`, `UuidV7Mother`, `UuidV8Mother` |
| Versioned UUID strings | `StringUuidV1Mother`, `StringUuidV3Mother`, `StringUuidV4Mother`, `StringUuidV5Mother`, `StringUuidV6Mother`, `StringUuidV7Mother`, `StringUuidV8Mother` |

Use versioned mothers when code branches on a UUID version. Use aggregate mothers when any supported UUID is acceptable.

## ULIDs

```python
from object_mother_pattern.mothers.identifiers import UlidMother
```

`UlidMother` generates 26-character uppercase ULIDs whose timestamp is between the Unix epoch and now.

## World Identifiers

```python
from object_mother_pattern.mothers.identifiers.world import Iso3166Alpha2CodeMother, VinMother
```

| Mother | Typical Uses |
| --- | --- |
| `Bcp47LanguageTagMother` | BCP 47 language tags such as `es` or `es-ES`, with `language()` and `language_region()` helpers. |
| `CountryTldMother` | Country code top-level domains such as `.es`. |
| `Iso3166Alpha2CodeMother` | ISO 3166-1 alpha-2 codes, all 249 assigned codes in upper case. |
| `Iso3166Alpha3CodeMother` | ISO 3166-1 alpha-3 codes, all 249 assigned codes in upper case. |
| `Iso3166NumericCodeMother` | ISO 3166-1 numeric codes as `int`. |
| `PhoneCodeMother` | International dialling codes such as `+34`. |
| `VinMother` | 17-character VINs with a valid check digit. |

## Spanish Identifiers

```python
from object_mother_pattern.mothers.identifiers.countries.spain import DniMother, VehiclePlateMother
```

| Mother | Typical Uses |
| --- | --- |
| `DniMother` | Spanish DNI values. |
| `NieMother` | Spanish NIE values. |
| `NifMother` | Spanish NIF values. |
| `NussMother` | Spanish social security identifier values. |
| `PassportMother` | Spanish passport-like values. |
| `PhoneNumberMother` | Spanish mobile and landline numbers, with optional country prefix and digit grouping. |
| `VehiclePlateMother` | Any supported Spanish vehicle plate format; supports `plate_type`, `exclude` and `string_case`. |

`PhoneNumberMother` has helpers for the number type and the country prefix:

| Helper | Value |
| --- | --- |
| `mobile()` | Number that starts with 6 or 7. |
| `landline()` | Number that starts with 8 or 9. |
| `with_plus_34_prefix()` | Number with the `+34` prefix and one space. |
| `with_34_prefix()` | Number with the `34` prefix and one space. |
| `with_0034_prefix()` | Number with the `0034` prefix and one space. |
| `without_country_code()` | Number without a country prefix. |

## Spanish Vehicle Plates

Specific vehicle-plate mothers are available from `object_mother_pattern.mothers.identifiers.countries.spain`.

| Family | Examples |
| --- | --- |
| Ordinary plates | `OrdinaryVehiclePlateMother`, `OrdinaryTruckVehiclePlateMother`, `TwoWheelsVehiclePlateMother` |
| Temporary plates | `TemporalCompanyNotRegisteredVehiclePlateMother`, `TemporalCompanyRegisteredVehiclePlateMother`, `TemporalPrivateIndividualVehiclePlateMother` |
| Official and service plates | `CivilGuardVehiclePlateMother`, `NationalPoliceVehiclePlateMother`, `StateMotorPoolVehiclePlateMother`, `NavyVehiclePlateMother`, `ArmyVehiclePlateMother`, `AirForceVehiclePlateMother` |
| Diplomatic and international plates | `DiplomaticCorpsVehiclePlateMother`, `ConsularCorpsVehiclePlateMother`, `InternationalOrganizationVehiclePlateMother` |
| Other supported formats | `AdministrativeTechnicianVehiclePlateMother`, `CanariasPoliceVehiclePlateMother`, `CatalanPoliceVehiclePlateMother`, `EspecialVehiclePlateMother`, `HistoricalVehiclePlateMother`, `MinistryDevelopmentVehiclePlateMother`, `MinistryEnvironmentVehiclePlateMother`, `ProvincialSystemVehiclePlateMother` |

`VehiclePlateMother.create()` accepts a `VehiclePlateType` member or its string value in `plate_type` and `exclude`. The members are `ADMINISTRATIVE_TECHNICIAN`, `AIR_FORCE`, `ARMY`, `CANARIAS_POLICE`, `CATALAN_POLICE`, `CIVIL_GUARD`, `CONSULAR_CORPS`, `DIPLOMATIC_CORPS`, `ESPECIAL`, `HISTORICAL`, `INTERNATIONAL_ORGANIZATION`, `MINISTRY_DEVELOPMENT`, `MINISTRY_ENVIRONMENT`, `NATIONAL_POLICE`, `NAVY`, `ORDINARY_TRUCK`, `ORDINARY`, `PROVINCIAL_SYSTEM`, `STATE_MOTOR_POOL`, `TEMPORAL_COMPANY_NOT_REGISTERED`, `TEMPORAL_COMPANY_REGISTERED`, `TEMPORAL_PRIVATE_INDIVIDUAL`, `TWO_WHEELS`.

```python
from object_mother_pattern.mothers.identifiers.countries.spain import VehiclePlateMother, VehiclePlateType

ordinary = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY)
other = VehiclePlateMother.create(exclude=(VehiclePlateType.ORDINARY,))
```

## Guidance

- Generated identifiers are test fixtures, not proof of ownership or legal status.
- Use exact mothers when a test depends on a specific format.
- Use `invalid_value()` helpers when testing value validation in downstream value objects.
