"""
Object mother for date values.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import UTC, date, datetime, timedelta
from random import choice, randint

from value_object_pattern.usables import PositiveOrZeroIntegerValueObject
from value_object_pattern.usables.dates import DateValueObject

from object_mother_pattern.models import BaseMother

from .._calendar import out_of_range_windows, shift_years


class DateMother(BaseMother[date]):
    """
    Generate `date` values inside or outside explicit ranges.

    `DateMother.create()` defaults to the range from 100 years before the current UTC date through today. Pass
    `start_date` and `end_date` when tests need a specific business range, or use `out_of_range()` for negative-path
    boundary tests.

    Example:
    ```python
    from object_mother_pattern import DateMother

    date = DateMother.create()
    print(date)
    # >>> 2015-09-15
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: date | None = None,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> date:
        """
        Create a random date value within the provided range. If a specific date value is provided via `value`, it is
        returned after validation. Otherwise, the method generates a random date between `start_date` and `end_date`.
        By default, if not specified, `start_date` is set to 100 years before today and `end_date` is set to today
        (both inclusive).

        Args:
            value (date | None, optional): Specific value to return. Defaults to None.
            start_date (date | None, optional): The beginning of the date range. Defaults to None.
            end_date (date | None, optional): The end of the date range. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a date.
            TypeError: If the provided `start_date` is not a date.
            TypeError: If the provided `end_date` is not a date.
            ValueError: If `end_date` is older than `start_date`.

        Returns:
            date: A randomly date value within the provided range.

        Example:
        ```python
        from object_mother_pattern import DateMother

        date = DateMother.create()
        print(date)
        # >>> 2015-09-15
        ```
        """
        if value is not None:
            DateValueObject(value=value, title=cls.__name__)

            return value

        today = datetime.now(tz=UTC).date()
        if start_date is None:
            start_date = shift_years(value=today, years=-100)

        if end_date is None:
            end_date = today

        DateValueObject(value=start_date, title=cls.__name__, parameter='start_date')

        DateValueObject(value=end_date, title=cls.__name__, parameter='end_date')

        if start_date > end_date:
            raise ValueError(f'{cls.__name__} start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.')  # noqa: E501  # fmt: skip

        return start_date + timedelta(days=randint(a=0, b=(end_date - start_date).days))  # noqa: S311

    @classmethod
    def out_of_range(
        cls,
        *,
        start_date: date | None = None,
        end_date: date | None = None,
        range: int = 100,
    ) -> date:
        """
        Create a random date value that is either before the `start_date` or after the `end_date` by a time offset
        specified by the `range` parameter. By default, if `start_date` and `end_date` are not provided, they default
        to 100 years ago and today, respectively.

        Args:
            start_date (date | None, optional): The beginning of the date range. Defaults to None.
            end_date (date | None, optional): The end of the date range. Defaults to None.
            range (int, optional): The range of the date. Must be >= 0. Defaults to 100.

        Raises:
            TypeError: If the provided `start_date` is not a date.
            TypeError: If the provided `end_date` is not a date.
            ValueError: If `end_date` is older than `start_date`.
            TypeError: If the provided `range` is not an integer.
            ValueError: If `range` is a negative integer.
            ValueError: If no supported date exists out of the provided range.

        Returns:
            date: A randomly date value out of the provided range.

        Example:
        ```python
        from object_mother_pattern import DateMother

        date = DateMother.out_of_range()
        print(date)
        # >>> 1881-01-28
        ```
        """
        today = datetime.now(tz=UTC).date()
        if start_date is None:
            start_date = shift_years(value=today, years=-100)

        if end_date is None:
            end_date = today

        DateValueObject(value=start_date, title=cls.__name__, parameter='start_date')

        DateValueObject(value=end_date, title=cls.__name__, parameter='end_date')

        if start_date > end_date:
            raise ValueError(f'{cls.__name__} start_date <<<{start_date.isoformat()}>>> must be earlier than or equal to end_date <<<{end_date.isoformat()}>>>.')  # noqa: E501  # fmt: skip

        PositiveOrZeroIntegerValueObject(value=range, title=cls.__name__, parameter='range')

        windows = out_of_range_windows(
            start=start_date,
            end=end_date,
            years=range,
            minimum=date.min,
            maximum=date.max,
        )
        if not windows:
            raise ValueError(f'{cls.__name__} start_date <<<{start_date.isoformat()}>>> and end_date <<<{end_date.isoformat()}>>> must leave a supported date out of the range.')  # noqa: E501  # fmt: skip

        first, last = choice(seq=windows)  # noqa: S311

        return first + timedelta(days=randint(a=0, b=(last - first).days))  # noqa: S311
