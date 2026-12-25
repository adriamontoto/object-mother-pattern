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
        value (_DateType): Date or datetime to shift.
        years (int): Number of calendar years to add. Negative values shift into the past.

    Raises:
        ValueError: If the shifted year is outside the range supported by `date`.

    Returns:
        date | datetime: Shifted value of the same type as `value`.
    """
    year = value.year + years
    return value.replace(year=year, day=min(value.day, monthrange(year, value.month)[1])) + timedelta(0)


def out_of_range_windows(  # noqa: UP047 - Python 3.11 compatibility
    *,
    start: _DateType,
    end: _DateType,
    years: int,
    minimum: _DateType,
    maximum: _DateType,
) -> list[tuple[_DateType, _DateType]]:
    """
    Get the windows of dates or datetimes before `start` and after `end`.

    Each window begins one day away from its limit, so it is not empty when `years` is 0. A window is cut at the
    supported calendar limits, and it is left out when it has no room.

    Args:
        start (_DateType): Beginning of the range to avoid.
        end (_DateType): End of the range to avoid.
        years (int): Number of calendar years that each window covers.
        minimum (_DateType): Earliest supported value.
        maximum (_DateType): Latest supported value.

    Returns:
        list[tuple[date | datetime, date | datetime]]: First and last value of each window.
    """
    day = timedelta(days=1)
    windows: list[tuple[_DateType, _DateType]] = []

    if start - minimum >= day:
        try:
            first = shift_years(value=start, years=-years) - day
        except (OverflowError, ValueError):
            first = minimum

        windows.append((first, start - day))

    if maximum - end >= day:
        try:
            last = shift_years(value=end, years=years) + day
        except (OverflowError, ValueError):
            last = maximum

        windows.append((end + day, last))

    return windows
