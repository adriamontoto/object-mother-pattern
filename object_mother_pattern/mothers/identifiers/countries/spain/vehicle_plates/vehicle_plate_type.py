"""
Spanish vehicle plate type enumeration.
"""

from enum import StrEnum, unique


@unique
class VehiclePlateType(StrEnum):
    """
    Supported Spanish vehicle plate types for generated plate values.

    The enum is used by the aggregate vehicle plate mother to select or exclude a plate type while keeping tests
    explicit about the plate format they need.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers.countries.spain import VehiclePlateMother, VehiclePlateType

    plate = VehiclePlateMother.create(plate_type=VehiclePlateType.ORDINARY)
    print(plate)
    # >>> 3278SMB
    ```
    """

    ADMINISTRATIVE_TECHNICIAN = 'administrative_technician'
    AIR_FORCE = 'air_force'
    ARMY = 'army'
    CANARIAS_POLICE = 'canarias_police'
    CATALAN_POLICE = 'catalan_police'
    CIVIL_GUARD = 'civil_guard'
    CONSULAR_CORPS = 'consular_corps'
    DIPLOMATIC_CORPS = 'diplomatic_corps'
    ESPECIAL = 'especial'
    HISTORICAL = 'historical'
    INTERNATIONAL_ORGANIZATION = 'international_organization'
    MINISTRY_DEVELOPMENT = 'ministry_development'
    MINISTRY_ENVIRONMENT = 'ministry_environment'
    NATIONAL_POLICE = 'national_police'
    NAVY = 'navy'
    ORDINARY_TRUCK = 'ordinary_truck'
    ORDINARY = 'ordinary'
    PROVINCIAL_SYSTEM = 'provincial_system'
    STATE_MOTOR_POOL = 'state_motor_pool'
    TEMPORAL_COMPANY_NOT_REGISTERED = 'temporal_company_not_registered'
    TEMPORAL_COMPANY_REGISTERED = 'temporal_company_registered'
    TEMPORAL_PRIVATE_INDIVIDUAL = 'temporal_private_individual'
    TWO_WHEELS = 'two_wheels'
