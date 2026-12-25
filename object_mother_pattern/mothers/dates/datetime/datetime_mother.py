"""
DatetimeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import UTC, datetime, timedelta

from value_object_pattern.usables import PositiveOrZeroIntegerValueObject
from value_object_pattern.usables.dates import DatetimeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, now, randint

from .._calendar import out_of_range_windows, shift_years


class DatetimeMother(BaseMother[datetime]):
    """
    DatetimeMother class is responsible for creating random datetime values.

    Example:
    ```python
    from object_mother_pattern import DatetimeMother

    datetime = DatetimeMother.create()
    print(datetime)
    # >>> 2015-08-12 16:41:53.327767+00:00
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: datetime | None = None,
        start_datetime: datetime | None = None,
        end_datetime: datetime | None = None,
    ) -> datetime:
        """
        Create a random datetime value within the provided range. If a specific datetime value is provided via `value`,
        it is returned after validation. Otherwise, the method generates a random datetime between `start_datetime` and
        `end_datetime`. By default, if not specified, `start_datetime` is set to 100 years before today and
        `end_datetime` is set to today (both inclusive).

        Args:
            value (datetime | None, optional): Specific value to return. Defaults to None.
            start_datetime (datetime | None, optional): The beginning of the datetime range. Defaults to None.
            end_datetime (datetime | None, optional): The end of the datetime range. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a datetime.
            TypeError: If the provided `start_datetime` is not a datetime.
            TypeError: If the provided `end_datetime` is not a datetime.
            ValueError: If `end_datetime` is older than `start_datetime`.

        Returns:
            datetime: A randomly datetime value within the provided range.

        Example:
        ```python
        from object_mother_pattern import DatetimeMother

        datetime = DatetimeMother.create()
        print(datetime)
        # >>> 2015-08-12 16:41:53.327767+00:00
        ```
        """
        if value is not None:
            DatetimeValueObject(value=value, title=cls.__name__)

            return value

        today = now()
        if start_datetime is None:
            start_datetime = shift_years(value=today, years=-100)

        if end_datetime is None:
            end_datetime = today

        DatetimeValueObject(value=start_datetime, title=cls.__name__, parameter='start_datetime')

        DatetimeValueObject(value=end_datetime, title=cls.__name__, parameter='end_datetime')

        start_datetime = cls._force_utc(date=start_datetime)
        end_datetime = cls._force_utc(date=end_datetime)
        if start_datetime > end_datetime:
            raise ValueError(f'{cls.__name__} start_datetime <<<{start_datetime.isoformat()}>>> must be earlier than or equal to end_datetime <<<{end_datetime.isoformat()}>>>.')  # noqa: E501  # fmt: skip

        return cls._random_between(start=start_datetime, end=end_datetime)

    @classmethod
    def out_of_range(
        cls,
        *,
        start_datetime: datetime | None = None,
        end_datetime: datetime | None = None,
        range: int = 100,
    ) -> datetime:
        """
        Create a random datetime value that is either before the `start_datetime` or after the `end_datetime` by a time
        offset specified by the `range` parameter. By default, if `start_datetime` and `end_datetime` are not provided,
        they default to 100 years ago and today, respectively.

        Args:
            start_datetime (datetime | None, optional): The beginning of the datetime range. Defaults to None.
            end_datetime (datetime | None, optional): The end of the datetime range. Defaults to None.
            range (int, optional): The range of the datetime. Must be >= 0. Defaults to 100.

        Raises:
            TypeError: If the provided `start_datetime` is not a datetime.
            TypeError: If the provided `end_datetime` is not a datetime.
            ValueError: If `end_datetime` is older than `start_datetime`.
            TypeError: If the provided `range` is not an integer.
            ValueError: If `range` is a negative integer.
            ValueError: If no supported datetime exists out of the provided range.

        Returns:
            datetime: A randomly datetime value out of the provided range.

        Example:
        ```python
        from object_mother_pattern import DatetimeMother

        datetime = DatetimeMother.out_of_range()
        print(datetime)
        # >>> 2055-07-08 15:30:49.091827+00:00
        ```
        """
        today = now()
        if start_datetime is None:
            start_datetime = shift_years(value=today, years=-100)

        if end_datetime is None:
            end_datetime = today

        DatetimeValueObject(value=start_datetime, title=cls.__name__, parameter='start_datetime')

        DatetimeValueObject(value=end_datetime, title=cls.__name__, parameter='end_datetime')

        start_datetime = cls._force_utc(date=start_datetime)
        end_datetime = cls._force_utc(date=end_datetime)
        if start_datetime > end_datetime:
            raise ValueError(f'{cls.__name__} start_datetime <<<{start_datetime.isoformat()}>>> must be earlier than or equal to end_datetime <<<{end_datetime.isoformat()}>>>.')  # noqa: E501  # fmt: skip

        PositiveOrZeroIntegerValueObject(value=range, title=cls.__name__, parameter='range')

        windows = out_of_range_windows(
            start=start_datetime,
            end=end_datetime,
            years=range,
            minimum=datetime.min.replace(tzinfo=UTC),
            maximum=datetime.max.replace(tzinfo=UTC),
        )
        if not windows:
            raise ValueError(f'{cls.__name__} start_datetime <<<{start_datetime.isoformat()}>>> and end_datetime <<<{end_datetime.isoformat()}>>> must leave a supported datetime out of the range.')  # noqa: E501  # fmt: skip

        first, last = choice(seq=windows)  # noqa: S311

        return cls._random_between(start=first, end=last)

    @classmethod
    def _random_between(cls, *, start: datetime, end: datetime) -> datetime:
        """
        Create a random UTC datetime between `start` and `end` (both included), with microsecond precision.

        Args:
            start (datetime): First datetime of the range. Must be timezone-aware.
            end (datetime): Last datetime of the range. Must be timezone-aware.

        Returns:
            datetime: Random datetime inside the range.
        """
        microseconds = (end - start) // timedelta.resolution

        return start + timedelta(microseconds=randint(a=0, b=microseconds))  # noqa: S311

    @classmethod
    def _force_utc(cls, *, date: datetime) -> datetime:
        """
        Convert a datetime to UTC. A datetime without a timezone is taken as UTC.

        Args:
            date (datetime): The datetime to convert.

        Returns:
            datetime: UTC datetime.
        """
        if date.tzinfo is None:
            return date.replace(tzinfo=UTC)

        return date.astimezone(tz=UTC)
