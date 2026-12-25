"""
TimezoneMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import tzinfo
from functools import lru_cache
from zoneinfo import ZoneInfo, available_timezones

from value_object_pattern.usables.dates import TimezoneValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice


@lru_cache(maxsize=1)
def _get_timezones() -> tuple[str, ...]:
    """
    Get the available timezone keys, sorted so a seed always picks the same timezone.

    Returns:
        tuple[str, ...]: Sorted IANA timezone keys.
    """
    return tuple(sorted(available_timezones()))


class TimezoneMother(BaseMother[tzinfo]):
    """
    TimezoneMother class is responsible for creating random timezone objects.

    Example:
    ```python
    from object_mother_pattern.mothers.dates import TimezoneMother

    timezone = TimezoneMother.create()
    print(timezone)
    # >>> UTC
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: tzinfo | None = None) -> tzinfo:
        """
        Create a timezone object.

        Args:
            value (tzinfo | None, optional): Specific timezone object to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a tzinfo.

        Returns:
            tzinfo: A timezone object.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import TimezoneMother

        timezone = TimezoneMother.create()
        print(timezone)
        # >>> UTC
        ```
        """
        if value is not None:
            TimezoneValueObject(value=value, title=cls.__name__)

            return value

        return ZoneInfo(choice(seq=_get_timezones()))  # noqa: S311
