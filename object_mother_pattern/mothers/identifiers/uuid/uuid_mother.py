"""
Object mother for UUID values.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from uuid import UUID

from value_object_pattern.models.collections import SetValueObject
from value_object_pattern.usables.identifiers import UuidValueObject

from object_mother_pattern.models import BaseMother
from object_mother_pattern.models._random import choice

from .uuid_v1_mother import UuidV1Mother
from .uuid_v3_mother import UuidV3Mother
from .uuid_v4_mother import UuidV4Mother
from .uuid_v5_mother import UuidV5Mother
from .uuid_v6_mother import UuidV6Mother
from .uuid_v7_mother import UuidV7Mother
from .uuid_v8_mother import UuidV8Mother


class _ExcludeVersionsValueObject(SetValueObject[int]):
    """
    Ensure the provided value is a set of integers.
    """


class UuidMother(BaseMother[UUID]):
    """
    Generate UUID values across supported UUID versions.

    `UuidMother.create()` can return an explicit `UUID` after validation, or choose one of the supported
    version-specific mothers. Use `exclude_versions` when a test must avoid a specific UUID version.

    Example:
    ```python
    from object_mother_pattern.mothers.identifiers import UuidMother

    uuid = UuidMother.create()
    print(uuid)
    # >>> 3e9e0f3a-64a3-474f-9127-368e723f389f
    ```
    """

    @classmethod
    @override
    def create(cls, *, value: UUID | None = None, exclude_versions: set[int] | None = None) -> UUID:
        """
        Create a random UUID value. If a specific UUID value is provided via `value`, it is returned after validation.
        Otherwise, the method generates a random UUID.

        Args:
            value (UUID | None, optional): Specific value to return. Defaults to None.
            exclude_versions (set[int] | None, optional): Specific UUID versions to exclude. Defaults to no exclusions.

        Raises:
            TypeError: If the provided `value` is not a UUID.
            TypeError: If the provided `exclude_versions` is not a set of integers.
            ValueError: If the provided `exclude_versions` is not a subset of {1, 3, 4, 5, 6, 7, 8}.

        Returns:
            UUID: A random universally unique identifier value.

        Example:
        ```python
        from object_mother_pattern.mothers.identifiers import UuidMother

        uuid = UuidMother.create()
        print(uuid)
        # >>> 3e9e0f3a-64a3-474f-9127-368e723f389f
        ```
        """
        if value is not None:
            UuidValueObject(value=value, title=cls.__name__)

            return value

        if exclude_versions is None:
            exclude_versions = set()

        _ExcludeVersionsValueObject(value=exclude_versions, title=cls.__name__, parameter='exclude_versions')

        all_versions = {1, 3, 4, 5, 6, 7, 8}
        if not exclude_versions.issubset(all_versions):
            raise ValueError(f'{cls.__name__} exclude_versions <<<{exclude_versions}>>> must be a subset of <<<{all_versions}>>>.')  # noqa: E501  # fmt: skip

        uuid_generators = {
            1: UuidV1Mother.create,
            3: UuidV3Mother.create,
            4: UuidV4Mother.create,
            5: UuidV5Mother.create,
            6: UuidV6Mother.create,
            7: UuidV7Mother.create,
            8: UuidV8Mother.create,
        }

        allowed_versions = all_versions - exclude_versions
        allowed_generators = [uuid_generators[version] for version in allowed_versions]

        return choice(seq=allowed_generators)()  # noqa: S311
