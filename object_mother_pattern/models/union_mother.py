"""
Base class for object mothers that combine other mothers.
"""

from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover


from inspect import isclass
from types import UnionType
from typing import Any, ClassVar, Generic, Iterable, TypeVar, Union, get_args, get_origin

from ._invalid_type import create_invalid_type
from ._random import choice
from .base_mother import BaseMother
from .enumeration_mother import EnumerationMother

M = TypeVar('M')


class UnionMother(BaseMother[Any], Generic[M]):  # noqa: UP046
    """
    Generate values with any of the mothers of a union.

    `UnionMother[IntegerMother | StringMother]` can be used inline or as the base of a named mother. `create()` can
    return a provided value that one of the mothers accepts, or select a random mother and create a value with it. The
    union can also contain `None`, enumeration mothers and other union mothers.

    ***This class must be parameterized with a union of mothers***.

    Example:
    ```python
    from object_mother_pattern import IntegerMother, StringMother
    from object_mother_pattern.models import UnionMother


    class IdentifierMother(UnionMother[IntegerMother | StringMother]):
        pass


    print(IdentifierMother.create())
    # >>> 42

    print(UnionMother[IntegerMother | StringMother].create())
    # >>> zFUmlsODZqzwyGjrOOqBtYzNwlJdOETalkXbuSegoQpgEnYQTCDeoifWrTQXMm
    ```
    """

    _mothers: ClassVar[tuple[Any, ...]] = ()
    _parameterized: ClassVar[dict[tuple[Any, ...], type[Any]]] = {}

    @classmethod
    def __class_getitem__(cls, item: Any) -> Any:
        """
        Return a mother for a union, which supports subclassing and inline use.

        Args:
            item (Any): Union of mothers used in `UnionMother[item]`.

        Raises:
            TypeError: If the mother is already parameterized.
            TypeError: If the class parameter is not a union.
            TypeError: If any type of the union is not a mother or None.

        Returns:
            Any: Subclass of `UnionMother` for the union. The same union always returns the same class.
        """
        if cls is not UnionMother:
            raise TypeError(f'{cls.__name__} is already parameterized.')

        if get_origin(tp=item) not in (Union, UnionType):
            raise TypeError(f'UnionMother[...] <<<{item}>>> must be a union of mothers. Got <<<{type(item).__name__}>>> type.')  # noqa: E501  # fmt: skip

        mothers = tuple(None if mother is type(None) else mother for mother in get_args(tp=item))
        for mother in mothers:
            if mother is not None and not (isclass(object=mother) and issubclass(mother, (BaseMother, EnumerationMother))):  # noqa: E501  # fmt: skip
                raise TypeError(f'UnionMother[...] <<<{mother}>>> must be a mother or None. Got <<<{type(mother).__name__}>>> type.')  # noqa: E501  # fmt: skip

        # Unions with the same types in another order are equal, so the tuple is the key to keep the order.
        if mothers not in cls._parameterized:
            label = ' | '.join('None' if mother is None else mother.__name__ for mother in mothers)
            cls._parameterized[mothers] = type(f'UnionMother[{label}]', (cls,), {'_mothers': mothers})

        return cls._parameterized[mothers]

    @override
    def __init_subclass__(cls, **kwargs: Any) -> None:
        """
        Ensure that a concrete mother declares its union.

        Args:
            **kwargs (Any): Keyword arguments forwarded to the parent class hook.

        Raises:
            TypeError: If the subclass is not parameterized with `UnionMother[M]`.
        """
        # The BaseMother hook only accepts classes that are directly parameterized as BaseMother[T], so it is skipped.
        super(BaseMother, cls).__init_subclass__(**kwargs)

        if not cls._mothers:
            raise TypeError('UnionMother must be parameterized, e.g. "class IdentifierMother(UnionMother[IntegerMother | StringMother])".')  # noqa: E501  # fmt: skip

    @classmethod
    @override
    def create(cls, *, value: Any | None = None) -> Any:
        """
        Create a value with one of the mothers of the union.

        If `value` is provided, the mothers validate it in the order of the union, and the result of the first one that
        accepts it is returned. Otherwise, a random mother creates the value. A `value` of None always asks for a random
        value, even when the union contains None.

        Args:
            value (Any | None, optional): Specific value to return. Defaults to None.

        Raises:
            TypeError: If the mother is not parameterized with a union.
            TypeError: If no mother accepts the provided `value`.

        Returns:
            Any: Value of one of the mothers of the union.

        Example:
        ```python
        from object_mother_pattern import IntegerMother, StringMother
        from object_mother_pattern.models import UnionMother

        value = UnionMother[IntegerMother | StringMother].create()
        print(value)
        # >>> 42
        ```
        """
        if not cls._mothers:
            raise TypeError('UnionMother must be parameterized, e.g. "UnionMother[IntegerMother | StringMother].create()".')  # noqa: E501  # fmt: skip

        if value is None:
            mother = choice(seq=cls._mothers)  # noqa: S311

            return None if mother is None else mother.create()

        last_error: Exception | None = None
        for mother in cls._mothers:
            if mother is None:
                continue

            try:
                return mother.create(value=value)

            except Exception as error:
                last_error = error

        label = ' | '.join('None' if mother is None else mother.__name__ for mother in cls._mothers)
        raise TypeError(f'{cls.__name__} value <<<{value}>>> must be accepted by one of the mothers <<<{label}>>>. Got <<<{type(value).__name__}>>> type.') from last_error  # noqa: E501  # fmt: skip

    @classmethod
    @override
    def invalid_type(cls, *, remove_types: Iterable[type[Any]] | None = None) -> Any:
        """
        Generate a value with a type that no mother of the union accepts.

        Args:
            remove_types (Iterable[type[Any]] | None, optional): Additional candidate types to exclude from the
            generated invalid values. Their subclasses are excluded too, except `bool` for `int` and `datetime` for
            `date`. Defaults to None.

        Raises:
            IndexError: If the mothers accept, or `remove_types` removes, every candidate type.

        Returns:
            Any: Value whose type differs from the types of the mothers and the excluded types.

        Example:
        ```python
        from object_mother_pattern import IntegerMother, StringMother
        from object_mother_pattern.models import UnionMother

        value = UnionMother[IntegerMother | StringMother].invalid_type()
        print(type(value) in (int, str))
        # >>> False
        ```
        """
        excluded_types: set[Any] = set() if remove_types is None else set(remove_types)
        excluded_types |= cls._target_types()

        while True:
            value = create_invalid_type(remove_types=excluded_types)
            if not cls._accepts(value=value):
                return value

            # Some mothers accept more types than the declared one, such as integers in FloatMother. The parent classes
            # are excluded too, because the candidate can be a parent of the created type, such as Path and PosixPath.
            excluded_types.update(type(value).__mro__)

    @classmethod
    def _target_types(cls) -> set[Any]:
        """
        Get the types that the mothers of the union create.

        Returns:
            set[Any]: Target types of the mothers, including the ones of nested union mothers.
        """
        types: set[Any] = set()
        for mother in cls._mothers:
            if mother is None:
                continue

            if issubclass(mother, UnionMother):
                types |= mother._target_types()

            elif issubclass(mother, EnumerationMother):
                types.add(mother._enumeration)

            else:
                types.add(mother._target_type())

        return types

    @classmethod
    def _accepts(cls, *, value: Any) -> bool:
        """
        Check if any mother of the union accepts a value.

        Args:
            value (Any): Value to check.

        Returns:
            bool: True if a mother accepts the value, otherwise False.
        """
        for mother in cls._mothers:
            if mother is None:
                continue

            try:
                mother.create(value=value)

            except Exception:  # noqa: S112
                continue

            return True

        return False
