"""
Random number generator shared by all the mothers, so a seed makes their values reproducible.
"""

from datetime import UTC, datetime, timedelta
from os import environ
from random import Random
from uuid import UUID

SEED_ENVIRONMENT_VARIABLE = 'OBJECT_MOTHER_PATTERN_SEED'

_RANDOM = Random()  # noqa: S311
_seeded_now: datetime | None = None
_last_ticks: dict[int, int] = {}

_UNIX_EPOCH = datetime(year=1970, month=1, day=1, tzinfo=UTC)
_GREGORIAN_OFFSET = 0x01B21DD213814000  # 100-nanosecond intervals from 1582-10-15 to 1970-01-01

choice = _RANDOM.choice
choices = _RANDOM.choices
getrandbits = _RANDOM.getrandbits
randbytes = _RANDOM.randbytes
randint = _RANDOM.randint
randrange = _RANDOM.randrange
sample = _RANDOM.sample
uniform = _RANDOM.uniform


def seed(value: int | None) -> None:
    """
    Seed the random number generator of the mothers.

    A seed also fixes the current time of the mothers to the start of the current UTC day, so values that depend on the
    current time stay the same during that day. `None` seeds from the operating system and uses the real time again.

    Args:
        value (int | None): Seed of the random number generator, or None to make the values unpredictable again.
    """
    global _seeded_now  # noqa: PLW0603

    _RANDOM.seed(a=value)
    _last_ticks.clear()
    _seeded_now = None if value is None else datetime.now(tz=UTC).replace(hour=0, minute=0, second=0, microsecond=0)


def now() -> datetime:
    """
    Get the current UTC time of the mothers.

    Returns:
        datetime: Start of the current UTC day when the mothers are seeded, otherwise the real current UTC time.
    """
    if _seeded_now is not None:
        return _seeded_now

    return datetime.now(tz=UTC)


def random_uuid(*, version: int) -> UUID:
    """
    Create a UUID of a version from random bits, so a seed makes it reproducible.

    Args:
        version (int): UUID version, from 1 to 8.

    Returns:
        UUID: UUID with the version and RFC 4122 variant bits set and the other bits random.
    """
    number = getrandbits(128)
    number &= ~(0xF000 << 64)
    number |= version << 76
    number &= ~(0xC000 << 48)
    number |= 0x8000 << 48

    return UUID(int=number)


def time_uuid(*, version: int) -> UUID:
    """
    Create a time-based UUID of version 1, 6 or 7 from the current time of the mothers and random bits.

    Each UUID of a version has a later timestamp than the previous one, so they sort in creation order like the UUIDs
    of the standard library, and a seed makes them reproducible.

    Args:
        version (int): UUID version, 1, 6 or 7.

    Returns:
        UUID: UUID with the current timestamp, the version and RFC 4122 variant bits, and random clock and node bits.
    """
    microseconds = (now() - _UNIX_EPOCH) // timedelta(microseconds=1)
    random_bits = random_uuid(version=version).int & ((1 << 64) - 1)

    if version == 7:
        # Milliseconds in the first 48 bits and the fraction of the millisecond in the 12 bits after the version.
        ticks = _next_ticks(version=version, ticks=microseconds * 4096 // 1000)

        return UUID(int=(ticks >> 12) << 80 | version << 76 | (ticks & 0xFFF) << 64 | random_bits)

    ticks = _next_ticks(version=version, ticks=microseconds * 10 + _GREGORIAN_OFFSET)
    if version == 1:
        high = (ticks & 0xFFFFFFFF) << 32 | ((ticks >> 32) & 0xFFFF) << 16 | version << 12 | (ticks >> 48) & 0xFFF
    else:
        high = (ticks >> 28) << 32 | ((ticks >> 12) & 0xFFFF) << 16 | version << 12 | ticks & 0xFFF

    return UUID(int=high << 64 | random_bits)


def _next_ticks(*, version: int, ticks: int) -> int:
    """
    Get a timestamp later than the previous one of the same UUID version.

    Args:
        version (int): UUID version.
        ticks (int): Current timestamp in the units of the version.

    Returns:
        int: The current timestamp, or the previous one plus one when the clock has not moved forward.
    """
    ticks = max(ticks, _last_ticks.get(version, -1) + 1)
    _last_ticks[version] = ticks

    return ticks


def seed_from_environment() -> None:
    """
    Seed the random number generator from the `OBJECT_MOTHER_PATTERN_SEED` environment variable when it is set.

    Raises:
        ValueError: If the environment variable is not an integer.
    """
    value = environ.get(SEED_ENVIRONMENT_VARIABLE)
    if value is None:
        return

    try:
        number = int(value)
    except ValueError:
        raise ValueError(f'{SEED_ENVIRONMENT_VARIABLE} <<<{value}>>> must be an integer.') from None  # noqa: E501  # fmt: skip

    seed(value=number)


seed_from_environment()
