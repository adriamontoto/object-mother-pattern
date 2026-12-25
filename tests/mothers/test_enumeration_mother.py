from enum import Enum, auto, unique
from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.models import EnumerationMother


@unique
class _TestEnum(Enum):
    VALUE_1 = auto()
    VALUE_2 = auto()
    VALUE_3 = auto()


class TestEnumMother(EnumerationMother[_TestEnum]):
    pass


@mark.unit_testing
def test_enumeration_mother_init_method_can_be_instantiated() -> None:
    EnumerationMother()


@mark.unit_testing
def test_enumeration_mother_init_subclass_method_invalid_type() -> None:
    value = EnumerationMother.invalid_type(remove_types=(list, set, tuple, dict))

    with assert_raises(
        expected_exception=TypeError,
        match=r'EnumerationMother\[.*\] <<<.*>>> must be an Enum subclass. Got <<<.*>>> type.',
    ):

        class BooleanMother(EnumerationMother[value]):  # type: ignore[ty:invalid-type-form]
            pass


@mark.unit_testing
def test_enumeration_mother_init_subclass_method_without_parameterization() -> None:
    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='EnumerationMother must be parameterized, e.g. "class ColorMother(EnumerationMother[ColorEnumeration])".'),  # noqa: E501
    ):  # fmt: skip

        class ColorMother(EnumerationMother):  # type: ignore[ty:missing-type-argument]
            pass


@mark.unit_testing
def test_enumeration_mother_create_method_happy_path() -> None:
    assert TestEnumMother().create() in tuple(_TestEnum)


@mark.unit_testing
def test_enumeration_mother_create_method_with_value() -> None:
    expected_value = _TestEnum.VALUE_1

    result = TestEnumMother.create(value=expected_value)

    assert result == expected_value


@mark.unit_testing
def test_enumeration_mother_create_method_with_invalid_value_type() -> None:
    value = EnumerationMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TestEnumMother value <<<{value}>>> must be from the enumeration <<<_TestEnum>>>. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TestEnumMother.create(value=value)


@mark.unit_testing
def test_enumeration_mother_create_method_with_exclude() -> None:
    excluded_values = [_TestEnum.VALUE_1, _TestEnum.VALUE_2]

    result = TestEnumMother.create(exclude=excluded_values)
    assert result not in excluded_values
    assert result == _TestEnum.VALUE_3


@mark.unit_testing
def test_enumeration_mother_create_method_with_exclude_single_value() -> None:
    excluded_values = [_TestEnum.VALUE_1]

    result = TestEnumMother.create(exclude=excluded_values)
    assert result not in excluded_values
    assert result in [_TestEnum.VALUE_2, _TestEnum.VALUE_3]


@mark.unit_testing
def test_enumeration_mother_create_method_with_exclude_all_values() -> None:
    excluded_values = list(_TestEnum)

    with assert_raises(
        expected_exception=ValueError,
        match='TestEnumMother exclude must not contain all the values of <<<_TestEnum>>>.',
    ):
        TestEnumMother.create(exclude=excluded_values)


@mark.unit_testing
def test_enumeration_mother_create_method_with_exclude_invalid_type() -> None:
    excluded_value = TestEnumMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'TestEnumMother exclude <<<{excluded_value}>>> must be from the enumeration <<<_TestEnum>>>. Got <<<{type(excluded_value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        TestEnumMother.create(exclude=[excluded_value])


@mark.unit_testing
def test_enumeration_mother_invalid_type_method() -> None:
    result = EnumerationMother.invalid_type()

    assert type(result) is not Enum
