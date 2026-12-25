"""
Abstract base class for typed object mothers.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from abc import ABC, abstractmethod
from inspect import isclass
from typing import Any, Generic, Iterable, TypeVar, get_args, get_origin

from value_object_pattern import ValueObject
from value_object_pattern.models.collections import ListValueObject
from value_object_pattern.usables import IntegerValueObject

from ._invalid_type import create_invalid_type
from ._random import seed

T = TypeVar('T')


class BaseMother(ABC, Generic[T]):  # noqa: UP046
    """
    Define the common contract for object mother classes.

    Concrete mothers subclass `BaseMother[T]`, implement `create()`, and usually support two paths: return an explicit
    `value` after validation, or generate a random value that satisfies the mother invariants. The base class records
    the declared target type so test suites can ask a mother for a value of a different type through `invalid_type()`.

    ***This class is abstract and should not be instantiated directly***.

    Example:
    ```python
    from random import randint

    from value_object_pattern.usables import PositiveIntegerValueObject

    from object_mother_pattern.models import BaseMother


    class PositiveIntegerMother(BaseMother[int]):
        @classmethod
        def create(cls, *, value: int | None = None) -> int:
            if value is not None:
                PositiveIntegerValueObject(value=value, title=cls.__name__)

                return value

            return randint(a=1, b=100)
    ```
    """

    _type: type

    @override
    def __init_subclass__(cls, **kwargs: Any) -> None:
        """
        Capture and validate the target type declared by a concrete mother.

        Subclasses must be parameterized as `BaseMother[T]`. If `T` is a `value_object_pattern.ValueObject` subclass,
        the inner value-object type is recorded so invalid-type generation excludes the value type rather than the
        wrapper class.

        Args:
            **kwargs (Any): Keyword arguments forwarded to the parent class hook.

        Raises:
            TypeError: If the class parameter is not a type-like value.
            TypeError: If the subclass is not parameterized with `BaseMother[T]`.
        """
        super().__init_subclass__(**kwargs)

        for base in getattr(cls, '__orig_bases__', ()):
            if get_origin(tp=base) is BaseMother:
                mother_type, *_ = get_args(tp=base)

                if not isclass(object=mother_type) and get_origin(tp=mother_type) is None:
                    raise TypeError(f'BaseMother[...] <<<{mother_type}>>> must be a type. Got <<<{type(mother_type).__name__}>>> type.')  # noqa: E501  # fmt: skip

                if isclass(object=mother_type) and issubclass(mother_type, ListValueObject):
                    # List value objects report their item type, so the wrapped primitive is recorded as list.
                    mother_type = list

                elif isclass(object=mother_type) and issubclass(mother_type, ValueObject):
                    mother_type = cls._builtin_type(mother_type=mother_type.type())

                cls._type = mother_type
                return

        raise TypeError('BaseMother must be parameterized, e.g. "class BooleanMother(BaseMother[bool])".')

    @staticmethod
    def _builtin_type(*, mother_type: Any) -> Any:
        """
        Reduce a value-object inner type to the builtin primitive it accepts.

        Enumeration value objects report their enumeration class (for example a `StrEnum`) as inner type, but they
        accept the builtin primitive, so that primitive is the type invalid-value helpers must exclude.

        Args:
            mother_type (Any): Inner type reported by the value object.

        Returns:
            Any: The matching builtin primitive, or `mother_type` unchanged when it is not a primitive subclass.
        """
        if isclass(object=mother_type):
            for primitive in (bool, int, float, str, bytes):
                if issubclass(mother_type, primitive):
                    return primitive

        return mother_type

    @classmethod
    @abstractmethod
    def create(cls, *, value: Any | None = None) -> T:
        """
        Create a value of the mother's target type.

        Concrete mothers should validate and return a provided `value` when supplied. Without `value`, they should
        generate a random value that satisfies the same invariants.

        Args:
            value (Any | None, optional): Specific value to return. Defaults to None.

        Returns:
            T: Valid value for the concrete mother.
        """

    @classmethod
    def invalid_type(cls, *, remove_types: Iterable[type[Any]] | None = None) -> Any:
        """
        Generate a value with a type that should be invalid for this mother.

        This helper is intended for negative-path tests. It automatically removes the concrete mother's target type when
        available, then randomly selects from number, text, binary, collection, date, identifier, network, path,
        pattern, enumeration and plain object types. It never returns `None`, a function or a class.

        Args:
            remove_types (Iterable[type[Any]] | None, optional): Additional candidate types to exclude from the
            generated invalid values. Their subclasses are excluded too, except `bool` for `int` and `datetime` for
            `date`. Defaults to None.

        Returns:
            Any: Value whose type differs from the excluded types.

        Example:
        ```python
        from object_mother_pattern import IntegerMother

        value = IntegerMother.invalid_type(remove_types=(bool,))
        print(type(value) in (int, bool))
        # >>> False
        ```
        """
        remove_types = set() if remove_types is None else set(remove_types)
        if hasattr(cls, '_type'):
            remove_types.add(cls._target_type())

        return create_invalid_type(remove_types=remove_types)

    @classmethod
    def seed(cls, *, value: int | None) -> None:
        """
        Seed the random values of all the mothers, so the same seed creates the same values again.

        A seed also fixes the current time of the mothers to the start of the current UTC day, so date, datetime, ULID
        and UUID values stay the same during that day. `None` makes the values unpredictable again. The
        `OBJECT_MOTHER_PATTERN_SEED` environment variable seeds the mothers on import, and pytest-randomly seeds them
        before each test with its `--randomly-seed` value.

        Args:
            value (int | None): Seed of the random values, or None to make them unpredictable again.

        Raises:
            TypeError: If the provided `value` is not an integer.

        Example:
        ```python
        from object_mother_pattern import IntegerMother
        from object_mother_pattern.models import BaseMother

        BaseMother.seed(value=42)
        first = IntegerMother.create()

        BaseMother.seed(value=42)
        print(IntegerMother.create() == first)
        # >>> True
        ```
        """
        if value is not None:
            IntegerValueObject(value=value, title=cls.__name__, parameter='value')

        seed(value=value)

    @classmethod
    def _target_type(cls) -> Any:
        """
        Return the runtime class of the concrete mother's target type.

        Parameterized generic targets such as `list[T]` or `dict[K, V]` are reduced to their origin class (`list` or
        `dict`), so invalid-value helpers exclude the values the mother actually accepts.

        Returns:
            Any: The target runtime class, or `None` when the class declares no target type.
        """
        mother_type = getattr(cls, '_type', None)

        return get_origin(tp=mother_type) or mother_type
