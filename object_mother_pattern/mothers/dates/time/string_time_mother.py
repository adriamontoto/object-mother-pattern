"""
StringTimeMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import time

from value_object_pattern.usables.dates import StringTimeValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives import StringMother

from .time_mother import TimeMother


class StringTimeMother(BaseMother[str]):
    """
    StringTimeMother class is responsible for creating random string time values in ISO 8601 format. Generated values do
    not have a timezone, and they omit the microseconds when they are 0.

    Example:
    ```python
    from object_mother_pattern.mothers.dates import StringTimeMother

    time = StringTimeMother.create()
    print(time)
    # >>> 16:41:53.327767
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: str | None = None,
        start_time: time | None = None,
        end_time: time | None = None,
    ) -> str:
        """
        Create a random string time value within the provided range. If a specific value is provided via `value`, it is
        returned after validation. Otherwise, a random string time value between `start_time` and `end_time` (both
        included) is generated. By default, the range is the whole day.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            start_time (time | None, optional): The beginning of the time range. Defaults to None.
            end_time (time | None, optional): The end of the time range. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.
            TypeError: If the provided `start_time` is not a time.
            TypeError: If the provided `end_time` is not a time.
            ValueError: If `start_time` or `end_time` has a timezone.
            ValueError: If `start_time` is later than `end_time`.

        Returns:
            str: A random string time value within the provided range.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import StringTimeMother

        time = StringTimeMother.create()
        print(time)
        # >>> 16:41:53.327767
        ```
        """
        if value is not None:
            StringTimeValueObject(value=value, title=cls.__name__)

            return value

        return TimeMother.create(start_time=start_time, end_time=end_time).isoformat()

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid string value.

        Returns:
            str: Invalid string.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import StringTimeMother

        value = StringTimeMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()
