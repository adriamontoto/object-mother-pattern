from collections.abc import Callable, Hashable
from re import escape
from typing import cast

from pytest import mark, raises as assert_raises

from object_mother_pattern.models import DictMother
from object_mother_pattern.mothers import IntegerMother, StringMother


def _unhashable_key() -> list[object]:
    return []


def _same_key() -> str:
    return 'same-key'


@mark.unit_testing
def test_dict_mother_create_method_happy_path() -> None:
    value = DictMother.create(
        min_length=1,
        max_length=3,
        key_mother=StringMother.snake_case,
        value_mother=IntegerMother.create,
    )

    assert type(value) is dict
    assert 1 <= len(value) <= 3
    assert all(type(key) is str for key in value)
    assert all(type(item) is int for item in value.values())


@mark.unit_testing
def test_dict_mother_create_method_default_keys_and_values() -> None:
    value: dict[object, object] = DictMother.create(min_length=2, max_length=2)

    assert value == {0: None, 1: None}


@mark.unit_testing
def test_dict_mother_create_method_with_value() -> None:
    value = {StringMother.snake_case(): IntegerMother.create()}

    assert DictMother.create(value=value) is value


@mark.unit_testing
def test_dict_mother_create_method_invalid_value_type() -> None:
    value = DictMother.invalid_type(remove_types=(dict,))

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DictMother value <<<{value}>>> must be a dict. Got <<<{type(value).__name__}>>> type.'),
    ):
        DictMother.create(value=value)


@mark.unit_testing
def test_dict_mother_create_method_invalid_min_length_type() -> None:
    min_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DictMother min_length <<<{min_length}>>> must be an integer. Got <<<{type(min_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DictMother.create(min_length=min_length)


@mark.unit_testing
def test_dict_mother_create_method_invalid_max_length_type() -> None:
    max_length = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DictMother max_length <<<{max_length}>>> must be an integer. Got <<<{type(max_length).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DictMother.create(max_length=max_length)


@mark.unit_testing
def test_dict_mother_create_method_negative_min_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='DictMother min_length <<<-1>>> must be a positive or zero integer.'),
    ):
        DictMother.create(min_length=-1)


@mark.unit_testing
def test_dict_mother_create_method_negative_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='DictMother max_length <<<-1>>> must be a positive or zero integer.'),
    ):
        DictMother.create(max_length=-1)


@mark.unit_testing
def test_dict_mother_create_method_min_length_greater_than_max_length() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='DictMother min_length <<<2>>> must be lower than or equal to max_length <<<1>>>.'),
    ):
        DictMother.create(min_length=2, max_length=1)


@mark.unit_testing
def test_dict_mother_create_method_invalid_key_mother_type() -> None:
    key_mother = DictMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DictMother key_mother <<<{key_mother}>>> must be callable. Got <<<{type(key_mother).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DictMother.create(key_mother=key_mother)


@mark.unit_testing
def test_dict_mother_create_method_invalid_value_mother_type() -> None:
    value_mother = DictMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'DictMother value_mother <<<{value_mother}>>> must be callable. Got <<<{type(value_mother).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        DictMother.create(value_mother=value_mother)


@mark.unit_testing
def test_dict_mother_create_method_unhashable_key_mother_value() -> None:
    key_mother = cast('Callable[[], Hashable]', _unhashable_key)

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern='DictMother key <<<[]>>> must be hashable. Got <<<list>>> type.'),
    ):
        DictMother.create(min_length=1, max_length=1, key_mother=key_mother)


@mark.unit_testing
def test_dict_mother_create_method_repeated_key_mother_value() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'DictMother key_mother <<<{_same_key}>>> must create at least <<<2>>> unique keys.'),
    ):
        DictMother.create(min_length=2, max_length=2, key_mother=_same_key)


@mark.unit_testing
def test_dict_mother_empty_method_happy_path() -> None:
    assert DictMother.empty() == {}


@mark.unit_testing
def test_dict_mother_of_length_method_happy_path() -> None:
    value = DictMother.of_length(
        length=3,
        key_mother=StringMother.snake_case,
        value_mother=IntegerMother.create,
    )

    assert len(value) == 3
    assert all(type(key) is str for key in value)
    assert all(type(item) is int for item in value.values())
