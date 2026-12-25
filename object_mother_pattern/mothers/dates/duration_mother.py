"""
DurationMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from datetime import timedelta

from value_object_pattern.usables.dates import DurationValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import randint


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
            DurationValueObject(value=value, title=cls.__name__)

            return value

        DurationValueObject(value=min, title=cls.__name__, parameter='min')

        DurationValueObject(value=max, title=cls.__name__, parameter='max')

        if min > max:
            raise ValueError(f'{cls.__name__} min <<<{min}>>> must be lower than or equal to max <<<{max}>>>.')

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

        Example:
        ```python
        from object_mother_pattern.mothers.dates import DurationMother

        duration = DurationMother.positive()
        print(duration)
        # >>> 47 days, 16:12:50.708826
        ```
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

        Example:
        ```python
        from object_mother_pattern.mothers.dates import DurationMother

        duration = DurationMother.positive_or_zero()
        print(duration)
        # >>> 12 days, 0:55:19.211918
        ```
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

        Example:
        ```python
        from object_mother_pattern.mothers.dates import DurationMother

        duration = DurationMother.negative()
        print(duration)
        # >>> -22 days, 8:11:12.484781
        ```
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

        Example:
        ```python
        from object_mother_pattern.mothers.dates import DurationMother

        duration = DurationMother.negative_or_zero()
        print(duration)
        # >>> -86 days, 13:11:13.759912
        ```
        """
        return cls.create(min=min, max=timedelta(0))
