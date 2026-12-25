"""
TimeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import date, datetime, time, timedelta
from random import randint

from object_mother_pattern.models import BaseMother


class TimeMother(BaseMother[time]):
    """
    TimeMother class is responsible for creating random time values. Generated values do not have a timezone.

    Example:
    ```python
    from object_mother_pattern.mothers.dates import TimeMother

    time = TimeMother.create()
    print(time)
    # >>> 16:41:53.327767
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: time | None = None,
        start_time: time | None = None,
        end_time: time | None = None,
    ) -> time:
        """
        Create a random time value within the provided range. If a specific value is provided via `value`, it is
        returned after validation. Otherwise, a random time value between `start_time` and `end_time` (both included) is
        generated. By default, the range is the whole day.

        Args:
            value (time | None, optional): Specific value to return. Defaults to None.
            start_time (time | None, optional): The beginning of the time range. Defaults to None.
            end_time (time | None, optional): The end of the time range. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a time.
            TypeError: If the provided `start_time` is not a time.
            TypeError: If the provided `end_time` is not a time.
            ValueError: If `start_time` or `end_time` has a timezone.
            ValueError: If `start_time` is later than `end_time`.

        Returns:
            time: A random time value within the provided range.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import TimeMother

        time = TimeMother.create()
        print(time)
        # >>> 16:41:53.327767
        ```
        """
        if value is not None:
            if type(value) is not time:
                raise TypeError('TimeMother value must be a time.')

            return value

        if start_time is None:
            start_time = time.min

        if end_time is None:
            end_time = time.max

        if type(start_time) is not time:
            raise TypeError('TimeMother start_time must be a time.')

        if type(end_time) is not time:
            raise TypeError('TimeMother end_time must be a time.')

        if start_time.tzinfo is not None or end_time.tzinfo is not None:
            raise ValueError('TimeMother start_time and end_time must not have a timezone.')

        if start_time > end_time:
            raise ValueError('TimeMother start_time must be earlier than or equal to end_time.')

        start = datetime.combine(date=date.min, time=start_time)
        end = datetime.combine(date=date.min, time=end_time)
        microseconds = (end - start) // timedelta(microseconds=1)

        return (start + timedelta(microseconds=randint(a=0, b=microseconds))).time()  # noqa: S311
