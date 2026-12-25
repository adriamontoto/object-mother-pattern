"""
DurationMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import timedelta
from random import randint

from object_mother_pattern.models import BaseMother


class DurationMother(BaseMother[timedelta]):
    """
    DurationMother class is responsible for creating random duration (`timedelta`) values.

    Example:
    ```python
    from object_mother_pattern.mothers.dates import DurationMother

    duration = DurationMother.create()
    print(duration)
    # >>> 12 days, 4:31:08.120934
    ```
    """

    @classmethod
    @override
    def create(
        cls,
        *,
        value: timedelta | None = None,
        min: timedelta = timedelta(days=-100),
        max: timedelta = timedelta(days=100),
    ) -> timedelta:
        """
        Create a random duration. If a specific value is provided via `value`, it is returned after validation.
        Otherwise, a random duration is generated within the provided range of `min` and `max` (both included).

        Args:
            value (timedelta | None, optional): Specific value to return. Defaults to None.
            min (timedelta, optional): Minimum value of the range. Defaults to -100 days.
            max (timedelta, optional): Maximum value of the range. Must be >= `min`. Defaults to 100 days.

        Raises:
            TypeError: If the provided `value` is not a timedelta.
            TypeError: If `min` is not a timedelta.
            TypeError: If `max` is not a timedelta.
            ValueError: If `min` is greater than `max`.

        Returns:
            timedelta: A random duration.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import DurationMother

        duration = DurationMother.create()
        print(duration)
        # >>> 12 days, 4:31:08.120934
        ```
        """
        if value is not None:
            if type(value) is not timedelta:
                raise TypeError('DurationMother value must be a timedelta.')

            return value

        if type(min) is not timedelta:
            raise TypeError('DurationMother min value must be a timedelta.')

        if type(max) is not timedelta:
            raise TypeError('DurationMother max value must be a timedelta.')

        if min > max:
            raise ValueError('DurationMother min value must be less than or equal to max value.')

        return min + timedelta(microseconds=randint(a=0, b=(max - min) // timedelta.resolution))  # noqa: S311

    @classmethod
    def positive(cls, *, max: timedelta = timedelta(days=100)) -> timedelta:
        """
        Create a random positive duration.

        Args:
            max (timedelta, optional): Upper bound of the duration. Must be > 0. Defaults to 100 days.

        Raises:
            TypeError: If `max` is not a timedelta.
            ValueError: If `max` is not > 0.

        Returns:
            timedelta: A random positive duration.
        """
        return cls.create(min=timedelta.resolution, max=max)

    @classmethod
    def positive_or_zero(cls, *, max: timedelta = timedelta(days=100)) -> timedelta:
        """
        Create a random positive duration (including 0).

        Args:
            max (timedelta, optional): Upper bound of the duration. Must be >= 0. Defaults to 100 days.

        Raises:
            TypeError: If `max` is not a timedelta.
            ValueError: If `max` is not >= 0.

        Returns:
            timedelta: A random positive duration (including 0).
        """
        return cls.create(min=timedelta(0), max=max)

    @classmethod
    def negative(cls, *, min: timedelta = timedelta(days=-100)) -> timedelta:
        """
        Create a random negative duration.

        Args:
            min (timedelta, optional): Lower bound of the duration. Must be < 0. Defaults to -100 days.

        Raises:
            TypeError: If `min` is not a timedelta.
            ValueError: If `min` is not < 0.

        Returns:
            timedelta: A random negative duration.
        """
        return cls.create(min=min, max=-timedelta.resolution)

    @classmethod
    def negative_or_zero(cls, *, min: timedelta = timedelta(days=-100)) -> timedelta:
        """
        Create a random negative duration (including 0).

        Args:
            min (timedelta, optional): Lower bound of the duration. Must be <= 0. Defaults to -100 days.

        Raises:
            TypeError: If `min` is not a timedelta.
            ValueError: If `min` is not <= 0.

        Returns:
            timedelta: A random negative duration (including 0).
        """
        return cls.create(min=min, max=timedelta(0))
