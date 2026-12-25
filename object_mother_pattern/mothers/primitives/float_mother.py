"""
FloatMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from fractions import Fraction
from math import ceil, floor
from typing import Any, Iterable

from value_object_pattern.usables import NumberValueObject, PositiveNumberValueObject, PositiveOrZeroIntegerValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, randint


class FloatMother(BaseMother[float]):
    """
    FloatMother class is responsible for creating random float values.

    Example:
    ```python
    from object_mother_pattern import FloatMother

    number = FloatMother.create(min=-4, max=15, decimals=5)
    print(number)
    # >>> 0.83396
    ```
    """

    _MAX_DECIMALS: int = 10

    @classmethod
    @override
    def create(  # noqa: C901
        cls,
        *,
        value: int | float | None = None,
        min: int | float = -1.0,
        max: int | float = 1.0,
        decimals: int | None = None,
    ) -> float:
        """
        Create a random float value. If a specific float value is provided via `value`, it is returned after validation.
        Otherwise, a random float value is generated within the provided range of `min` and `max` (both included) and if
        provided, rounded to the `decimals` number of decimal places, otherwise a random number of decimal places
        between 0 and 10.

        Args:
            value (int | float | None, optional): Specific value to return. Defaults to None.
            min (int | float, optional): Minimum value of the range. Defaults to -1.0.
            max (int | float, optional): Maximum value of the range. Must be >= `min`. Defaults to 1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None.

        Raises:
            TypeError: If the provided `value` is not an integer or a float.
            TypeError: If `min` is not an integer or a float.
            TypeError: If `max` is not an integer or a float.
            ValueError: If `min` is greater than `max`.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
            ValueError: If no value with `decimals` decimal places exists in the range.

        Returns:
            float: A randomly float rounded value to the specified number of decimal places.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.create(min=-4, max=15, decimals=5)
        print(number)
        # >>> 0.83396
        ```
        """
        if value is not None:
            NumberValueObject(value=value, title=cls.__name__)

            return value

        NumberValueObject(value=min, title=cls.__name__, parameter='min')

        NumberValueObject(value=max, title=cls.__name__, parameter='max')

        if min > max:
            raise ValueError(f'{cls.__name__} min <<<{min}>>> must be lower than or equal to max <<<{max}>>>.')

        cls._ensure_decimals(decimals=decimals)

        return cls._between(min=Fraction(str(min)), max=Fraction(str(max)), decimals=decimals)

    @classmethod
    def _ensure_decimals(cls, *, decimals: int | None) -> None:
        """
        Validate the requested number of decimal places.

        Args:
            decimals (int | None): Number of decimal places, or None for a random number.

        Raises:
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
        """
        if decimals is None:
            return

        PositiveOrZeroIntegerValueObject(value=decimals, title=cls.__name__, parameter='decimals')

        if decimals > cls._MAX_DECIMALS:
            raise ValueError(f'{cls.__name__} decimals <<<{decimals}>>> must be lower than or equal to <<<{cls._MAX_DECIMALS}>>>.')  # noqa: E501  # fmt: skip

    @classmethod
    def _between(
        cls,
        *,
        min: Fraction,
        max: Fraction,
        decimals: int | None,
        exclude_min: bool = False,
        exclude_max: bool = False,
    ) -> float:
        """
        Create a random float between `min` and `max` that has at most `decimals` decimal places.

        The value is chosen among the multiples of `10 ** -decimals` inside the range, so rounding never moves it out of
        the range. If `decimals` is None, a random number of decimal places that fits the range is used. If none fits,
        the included limit of the range is returned.

        Args:
            min (Fraction): Lower limit of the range.
            max (Fraction): Upper limit of the range.
            decimals (int | None): Number of decimal places, or None for a random number.
            exclude_min (bool, optional): Whether `min` itself is excluded. Defaults to False.
            exclude_max (bool, optional): Whether `max` itself is excluded. Defaults to False.

        Raises:
            ValueError: If no value with `decimals` decimal places exists in the range.

        Returns:
            float: Random float inside the range.
        """
        ranges: list[tuple[int, int, int]] = []
        for places in range(cls._MAX_DECIMALS + 1) if decimals is None else (decimals,):
            scale = 10**places
            first = floor(min * scale) + 1 if exclude_min else ceil(min * scale)
            last = ceil(max * scale) - 1 if exclude_max else floor(max * scale)
            if first <= last:
                ranges.append((first, last, scale))

        if ranges:
            first, last, scale = choice(seq=ranges)  # noqa: S311
            return randint(a=first, b=last) / scale  # noqa: S311

        if decimals is not None:
            raise ValueError(f'{cls.__name__} decimals <<<{decimals}>>> must allow a value between <<<{float(min)}>>> and <<<{float(max)}>>>.')  # noqa: E501  # fmt: skip

        return float(max if exclude_min else min)

    @classmethod
    @override
    def invalid_type(cls, *, remove_types: Iterable[type[Any]] | None = None) -> Any:  # noqa: C901
        """
        Create an invalid type.

        Args:
            remove_types (Iterable[type[Any]] | None, optional): Iterable of types to remove. Defaults to None.

        Returns:
            Any: Invalid type.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        value = FloatMother.invalid_type(remove_types=(str,))
        print(type(value) in (int, float, str))
        # >>> False
        ```
        """
        remove_types = set() if remove_types is None else set(remove_types)
        remove_types.add(int)

        return super().invalid_type(remove_types=remove_types)

    @classmethod
    def positive(cls, *, max: int | float = 1.0, decimals: int | None = None) -> float:
        """
        Create a random positive float with an upper bound of `max`, greater than 0 and less than or equal to `max`.

        Args:
            max (int | float, optional): Upper bound for the positive float. Must be > 0. Defaults to 1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None, which will generate a random number of decimals between 0 and 10.

        Raises:
            TypeError: If `max` is not an integer or a float.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
            ValueError: If no value with `decimals` decimal places exists in the range.
            ValueError: If `max` is not greater than 0.

        Returns:
            float: A randomly generated positive float value.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.positive(max=10.0, decimals=2)
        print(number)
        # >>> 0.4
        ```
        """
        PositiveNumberValueObject(value=max, title=cls.__name__, parameter='max')
        cls._ensure_decimals(decimals=decimals)

        return cls._between(min=Fraction(0), max=Fraction(str(max)), decimals=decimals, exclude_min=True)

    @classmethod
    def positive_or_zero(cls, *, max: int | float = 1.0, decimals: int | None = None) -> float:
        """
        Create a random positive float (including 0) with an upper bound of `max`, from 0 to `max` (both included).

        Args:
            max (int | float, optional): Upper bound for the positive float. Must be >= 0. Defaults to 1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None, which will generate a random number of decimals between 0 and 10.

        Raises:
            TypeError: If `max` is not an integer or a float.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
            ValueError: If no value with `decimals` decimal places exists in the range.
            ValueError: If `max` is less than 0.

        Returns:
            float: A randomly generated positive float value.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.positive_or_zero(max=10.0, decimals=2)
        print(number)
        # >>> 0.02
        ```
        """
        return cls.create(min=0.0, max=max, decimals=decimals)

    @classmethod
    def negative(cls, *, min: int | float = -1.0, decimals: int | None = None) -> float:
        """
        Create a random negative float with a lower bound of `min`, greater than or equal to `min` and less than 0.

        Args:
            min (int | float, optional): Lower bound for the negative float. Must be < 0. Defaults to -1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None, which will generate a random number of decimals between 0 and 10.

        Raises:
            TypeError: If `min` is not an integer or a float.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
            ValueError: If no value with `decimals` decimal places exists in the range.
            ValueError: If `min` is greater than or equal to 0.

        Returns:
            float: A randomly generated negative float value.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.negative(min=-10.0, decimals=2)
        print(number)
        # >>> -1.55
        ```
        """
        NumberValueObject(value=min, title=cls.__name__, parameter='min')

        if min >= 0:
            raise ValueError(f'{cls.__name__} min <<<{min}>>> must be lower than zero.')

        cls._ensure_decimals(decimals=decimals)

        return cls._between(min=Fraction(str(min)), max=Fraction(0), decimals=decimals, exclude_max=True)

    @classmethod
    def negative_or_zero(cls, *, min: int | float = -1.0, decimals: int | None = None) -> float:
        """
        Create a random negative float (including 0) with a lower bound of `min`, from `min` to 0 (both included).

        Args:
            min (int | float, optional): Lower bound for the negative float. Must be <= 0. Defaults to -1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None, which will generate a random number of decimals between 0 and 10.

        Raises:
            TypeError: If `min` is not an integer or a float.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.
            ValueError: If no value with `decimals` decimal places exists in the range.
            ValueError: If `min` is greater than 0.

        Returns:
            float: A randomly generated negative float value.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.negative_or_zero(min=-10.0, decimals=2)
        print(number)
        # >>> -2.94
        ```
        """
        return cls.create(min=min, max=0.0, decimals=decimals)

    @classmethod
    def out_of_range(  # noqa: C901
        cls,
        *,
        min: int | float = -1.0,
        max: int | float = 1.0,
        range: int | float = 1.0,
        decimals: int | None = None,
    ) -> float:
        """
        Create a random float value that is either less than `min` or greater than `max` (both excluded) by a range
        specified by the `range` parameter.

        Args:
            min (int | float, optional): The lower bound of the range. Defaults to -1.0.
            max (int | float, optional): The upper bound of the range. Defaults to 1.0.
            range (int | float, optional): The range offset. Must be > 0. Defaults to 1.0.
            decimals (int | None, optional): Number of decimal places for the float. Must be >= 0 and <= 10. Defaults
            to None, which will generate a random number of decimals between 0 and 10.

        Raises:
            TypeError: If `min` is not an integer or a float.
            TypeError: If `max` is not an integer or a float.
            ValueError: If `min` is greater than `max`.
            TypeError: If `range` is not an integer or a float.
            ValueError: If `range` is a non-positive number.
            TypeError: If `decimals` is not an integer.
            ValueError: If `decimals` is less than 0.
            ValueError: If `decimals` is greater than 10.

        Returns:
            float: A randomly generated float value out of the provided range.

        Example:
        ```python
        from object_mother_pattern import FloatMother

        number = FloatMother.out_of_range(min=0.0, max=10.0, decimals=2)
        print(number)
        # >>> -0.21
        ```
        """
        NumberValueObject(value=min, title=cls.__name__, parameter='min')

        NumberValueObject(value=max, title=cls.__name__, parameter='max')

        if min > max:
            raise ValueError(f'{cls.__name__} min <<<{min}>>> must be lower than or equal to max <<<{max}>>>.')

        PositiveNumberValueObject(value=range, title=cls.__name__, parameter='range')

        cls._ensure_decimals(decimals=decimals)

        lower_limit, upper_limit, offset = Fraction(str(min)), Fraction(str(max)), Fraction(str(range))
        if decimals is not None and offset < Fraction(1, 10**decimals):
            # A smaller offset could leave no value with the requested decimal places.
            offset = Fraction(1, 10**decimals)

        if choice(seq=(True, False)):  # noqa: S311
            return cls._between(min=lower_limit - offset, max=lower_limit, decimals=decimals, exclude_max=True)

        return cls._between(min=upper_limit, max=upper_limit + offset, decimals=decimals, exclude_min=True)
