"""
Calendar arithmetic for date and datetime mother boundaries.
"""

from calendar import monthrange
from datetime import date, datetime, timedelta
from typing import TypeVar

_DateType = TypeVar('_DateType', date, datetime)


def shift_years(*, value: _DateType, years: int) -> _DateType:  # noqa: UP047 - Python 3.11 compatibility
    """
    Shift a date or datetime by calendar years, clamping leap days to February's last day.

    Time, microsecond, and timezone fields are preserved. Zero-day arithmetic rebuilds the result the same way calendar
    offset arithmetic does, so an ambiguous datetime with `fold=1` is returned with `fold=0`.

    Args:
        value: Date or datetime to shift.
        years: Number of calendar years to add. Negative values shift into the past.

    Raises:
        ValueError: If the shifted year is outside the range supported by `date`.

    Returns:
        date | datetime: Shifted value of the same type as `value`.
    """
    year = value.year + years
    return value.replace(year=year, day=min(value.day, monthrange(year, value.month)[1])) + timedelta(0)
