"""
StringTimezoneMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from value_object_pattern.usables.dates import StringTimezoneValueObject

from object_mother_pattern.models import BaseMother

from .timezone_mother import TimezoneMother


class StringTimezoneMother(BaseMother[str]):
    """
    StringTimezoneMother class is responsible for creating random string timezone names.

    Example:
    ```python
    from object_mother_pattern.mothers.dates import StringTimezoneMother

    timezone = StringTimezoneMother.create()
    print(timezone)
    # >>> UTC
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> str:
        """
        Create a timezone name as a string.

        Args:
            value (str | None, optional): Specific timezone name to return. Defaults to None.

        Raises:
            TypeError: If the provided `value` is not a string.
            ValueError: If the provided `value` does not have a valid format.

        Returns:
            A timezone name as a string.

        Example:
        ```python
        from object_mother_pattern.mothers.dates import StringTimezoneMother

        timezone = StringTimezoneMother.create()
        print(timezone)
        # >>> UTC
        ```
        """
        if value is not None:
            StringTimezoneValueObject(value=value, title=cls.__name__)

            return value

        return str(TimezoneMother.create())
