"""
SemanticVersionMother module.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from random import randint

from object_mother_pattern.models import BaseMother
from object_mother_pattern.mothers.primitives.string_mother import StringMother


class SemanticVersionMother(BaseMother[str]):
    """
    SemanticVersionMother class is responsible for creating valid semantic version values. Generated values use the
    `major.minor.patch` format, without pre-release or build metadata. Each number is between 0 and 255.

    References:
        Semantic Versioning: https://semver.org

    Example:
    ```python
    from object_mother_pattern.mothers.internet import SemanticVersionMother

    version = SemanticVersionMother.create()
    print(version)
    # >>> 4.12.7
    ```
    """

    _MAX_NUMBER: int = 255

    @classmethod
    @override
    def create(
        cls,
        *,
        value: str | None = None,
        major: int | None = None,
        minor: int | None = None,
        patch: int | None = None,
    ) -> str:
        """
        Create a random semantic version. If a specific value is provided via `value`, it is returned after validation.
        Otherwise, a random valid semantic version is generated, using `major`, `minor` and `patch` when provided.

        Args:
            value (str | None, optional): Specific value to return. Defaults to None.
            major (int | None, optional): Fixed major number. Must be >= 0 and <= 255. Defaults to None, which generates
            a random number.
            minor (int | None, optional): Fixed minor number. Must be >= 0 and <= 255. Defaults to None, which generates
            a random number.
            patch (int | None, optional): Fixed patch number. Must be >= 0 and <= 255. Defaults to None, which generates
            a random number.

        Raises:
            TypeError: If the provided `value` is not a string.
            TypeError: If `major`, `minor` or `patch` is not an integer.
            ValueError: If `major`, `minor` or `patch` is less than 0.
            ValueError: If `major`, `minor` or `patch` is greater than 255.

        Returns:
            str: A valid semantic version.

        Example:
        ```python
        from object_mother_pattern.mothers.internet import SemanticVersionMother

        version = SemanticVersionMother.create()
        print(version)
        # >>> 4.12.7
        ```
        """
        if value is not None:
            if type(value) is not str:
                raise TypeError('SemanticVersionMother value must be a string.')

            return value

        major = cls._number(name='major', number=major)
        minor = cls._number(name='minor', number=minor)
        patch = cls._number(name='patch', number=patch)

        return f'{major}.{minor}.{patch}'

    @classmethod
    def _number(cls, *, name: str, number: int | None) -> int:
        """
        Validate a fixed version number, or create a random one when it is not provided.

        Args:
            name (str): Name of the version number, used in error messages.
            number (int | None): Fixed version number, or None to generate a random one.

        Raises:
            TypeError: If `number` is not an integer.
            ValueError: If `number` is less than 0.
            ValueError: If `number` is greater than 255.

        Returns:
            int: Version number between 0 and 255.
        """
        if number is None:
            return randint(a=0, b=cls._MAX_NUMBER)  # noqa: S311

        if type(number) is not int:
            raise TypeError(f'SemanticVersionMother {name} must be an integer.')

        if number < 0:
            raise ValueError(f'SemanticVersionMother {name} must be greater than or equal to 0.')

        if number > cls._MAX_NUMBER:
            raise ValueError(f'SemanticVersionMother {name} must be less than or equal to {cls._MAX_NUMBER}.')

        return number

    @classmethod
    def invalid_value(cls) -> str:
        """
        Create an invalid semantic version value.

        Returns:
            str: Invalid semantic version string.
        """
        return StringMother.invalid_value()
