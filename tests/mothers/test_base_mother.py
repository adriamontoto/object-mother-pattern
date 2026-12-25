from sys import version_info

if version_info >= (3, 12):
    from typing import override  # pragma: no cover
else:
    from typing_extensions import override  # pragma: no cover

from datetime import date
from enum import IntEnum, StrEnum
from importlib import util as importlib_util
from pathlib import Path
from re import escape
from types import ModuleType
from typing import Final, Mapping, Sequence

from pytest import mark, raises as assert_raises
from value_object_pattern import EnumerationValueObject, ValueObject
from value_object_pattern.models.collections import ListValueObject

from object_mother_pattern.models import BaseMother, DictMother, ListMother

PROJECT_ROOT: Final[Path] = Path(__file__).resolve().parents[2]
BASE_MOTHER_PATH: Final[Path] = PROJECT_ROOT / 'object_mother_pattern' / 'models' / 'base_mother.py'


def _load_base_mother(module_name: str, *, block_value_object: bool = False) -> ModuleType:
    import builtins
    import sys

    sys.modules.pop(module_name, None)

    original_import = builtins.__import__

    def fake_import(
        name: str,
        globals: Mapping[str, object] | None = None,  # noqa: A002
        locals: Mapping[str, object] | None = None,  # noqa: A002
        fromlist: Sequence[str] | None = None,
        level: int = 0,
    ) -> ModuleType:
        if block_value_object and name == 'value_object_pattern':
            raise ImportError
        return original_import(name, globals, locals, fromlist, level)

    builtins.__import__ = fake_import
    try:
        spec = importlib_util.spec_from_file_location(module_name, BASE_MOTHER_PATH)
        assert spec is not None and spec.loader is not None

        module = importlib_util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)

        return module
    finally:
        builtins.__import__ = original_import


class ColorEnumeration(StrEnum):
    RED = 'red'


class SizeEnumeration(IntEnum):
    SMALL = 1


class Color(EnumerationValueObject[ColorEnumeration]):
    pass


class Size(EnumerationValueObject[SizeEnumeration]):
    pass


class Birthday(ValueObject[date]):
    pass


class Scores(ValueObject[dict[str, int]]):
    pass


class Names(ListValueObject[str]):
    pass


class ColorMother(BaseMother[Color]):
    @classmethod
    @override
    def create(cls, *, value: str | None = None) -> Color:
        return Color(value=value if value is not None else ColorEnumeration.RED.value)


class SizeMother(BaseMother[Size]):
    @classmethod
    @override
    def create(cls, *, value: int | None = None) -> Size:
        return Size(value=value if value is not None else SizeEnumeration.SMALL.value)


class BirthdayMother(BaseMother[Birthday]):
    @classmethod
    @override
    def create(cls, *, value: date | None = None) -> Birthday:
        return Birthday(value=value if value is not None else date(year=2000, month=1, day=1))


class ScoresMother(BaseMother[Scores]):
    @classmethod
    @override
    def create(cls, *, value: dict[str, int] | None = None) -> Scores:
        return Scores(value=value if value is not None else {'ada': 1})


class NamesMother(BaseMother[Names]):
    @classmethod
    @override
    def create(cls, *, value: list[str] | None = None) -> Names:
        return Names(value=value if value is not None else ['Ada'])


@mark.unit_testing
def test_base_mother_init_method_abstract_class() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=(
            r"(?:Can't instantiate abstract class BaseMother with abstract method create"
            r"|Can't instantiate abstract class BaseMother without an implementation for abstract method 'create')"
        ),
    ):
        BaseMother()  # type: ignore[abstract]


@mark.unit_testing
def test_base_mother_init_subclass_method_invalid_type() -> None:
    value = BaseMother.invalid_type(remove_types=(list, set, tuple, dict))

    with assert_raises(
        expected_exception=TypeError,
        match=r'BaseMother\[.*\] <<<.*>>> must be a type. Got <<<.*>>> type.',
    ):

        class BooleanMother(BaseMother[value]):  # type: ignore[valid-type]
            pass


@mark.unit_testing
def test_base_mother_init_subclass_method_without_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='BaseMother must be parameterized, e.g. "class BooleanMother(BaseMother[bool])".'),
    ):

        class BooleanMother(BaseMother):  # type: ignore[type-arg]
            pass


@mark.unit_testing
def test_base_mother_init_subclass_method_without_value_object_dependency() -> None:
    module = _load_base_mother('base_mother_no_vo', block_value_object=True)

    assert module.HAS_VALUE_OBJECTS is False

    value = module.BaseMother.invalid_type(remove_types=(list, set, tuple, dict))

    with assert_raises(
        expected_exception=TypeError,
        match=r'BaseMother\[.*\] <<<.*>>> must be a type. Got <<<.*>>> type.',
    ):

        class BooleanMother(module.BaseMother[value]):  # type: ignore[name-defined, misc]
            pass


@mark.unit_testing
def test_base_mother_init_subclass_method_with_value_object_dependency() -> None:
    module = _load_base_mother('base_mother_with_vo')

    class IntegerValueObject(ValueObject[int]):
        pass

    class IntegerValueObjectMother(module.BaseMother[IntegerValueObject]):  # type: ignore[name-defined, misc]
        @classmethod
        def create(cls, *, value: int | None = None) -> IntegerValueObject:
            return IntegerValueObject(value=value if value is not None else 7)

    assert module.HAS_VALUE_OBJECTS is True
    assert IntegerValueObjectMother._type is int
    result = IntegerValueObjectMother.create()
    assert isinstance(result, IntegerValueObject)
    assert result.value == 7


@mark.unit_testing
def test_base_mother_init_subclass_method_string_enumeration_value_object() -> None:
    assert ColorMother._type is str


@mark.unit_testing
def test_base_mother_init_subclass_method_integer_enumeration_value_object() -> None:
    assert SizeMother._type is int


@mark.unit_testing
def test_base_mother_init_subclass_method_non_primitive_value_object() -> None:
    assert BirthdayMother._type is date


@mark.unit_testing
def test_base_mother_init_subclass_method_generic_value_object() -> None:
    assert ScoresMother._type == dict[str, int]


@mark.unit_testing
def test_base_mother_init_subclass_method_list_value_object() -> None:
    assert NamesMother._type is list


@mark.unit_testing
def test_base_mother_invalid_type_method_generic_list_target_type() -> None:
    for _ in range(100):
        assert type(ListMother.invalid_type()) is not list


@mark.unit_testing
def test_base_mother_invalid_type_method_generic_dict_target_type() -> None:
    for _ in range(100):
        assert type(DictMother.invalid_type()) is not dict
