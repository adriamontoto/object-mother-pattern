"""
CronExpressionMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.dates import CronExpressionValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice, randint, sample
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class CronExpressionMother(BaseMother[str]):
    """
    CronExpressionMother class is responsible for creating valid cron expression values. Generated values have five
    fields (minute, hour, day of month, month and day of week), separated by one space. Each field is `*`, a number, a
    range, a list or a step. Names such as `MON` and macros such as `@daily` are not generated.

    The day of month and the month are chosen independently, so an expression can select a date that never occurs.

    References:
        crontab: https://man7.org/linux/man-pages/man5/crontab.5.html

    Example:
    ```python
    from object_mother_pattern.mothers.dates import CronExpressionMother

    cron_expression = CronExpressionMother.create()
    print(cron_expression)
    # >>> */15 8-18 * * 1,3,5
    ```
    """

    _FIELD_LIMITS: tuple[tuple[int, int], ...] = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 6))

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a random cron expression. If a specific value is provided via `value`, it is returned after validation.
        Otherwise, a random valid cron expression is generated.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            str: A valid cron expression.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import CronExpressionMother

        cron_expression = CronExpressionMother.create()
        print(cron_expression)
        # >>> */15 8-18 * * 1,3,5
        ```
        """
        if value is not None:
            CronExpressionValueObject(value=value, title=cls.__name__)

            return value

        return ' '.join(cls._create_field(minimum=minimum, maximum=maximum) for minimum, maximum in cls._FIELD_LIMITS)

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid cron expression value.

        Returns:
            str: Invalid cron expression string.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import CronExpressionMother

        value = CronExpressionMother.invalid_value()
        print(value.isprintable())
        # >>> False
        ```
        """
        return StringMother.invalid_value()

    @classmethod
    def _create_field(cls, *, minimum: int, maximum: int) -> str:
        """
        Create a random cron field whose numbers are between `minimum` and `maximum` (both included).

        Args:
            minimum (int): The lowest number of the field.
            maximum (int): The highest number of the field.

        Returns:
            str: A cron field.
        """
        numbers = range(minimum, maximum + 1)
        start, end = sorted(sample(population=numbers, k=2))
        step = randint(a=2, b=(maximum - minimum) // 2)  # noqa: S311

        return choice(  # noqa: S311
            seq=(
                '*',
                str(start),
                f'{start}-{end}',
                ','.join(str(number) for number in sorted(sample(population=numbers, k=3))),
                f'*/{step}',
            )
        )
