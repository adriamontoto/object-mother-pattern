from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet import SemanticVersionValueObject

from object_mother_pattern.mothers import IntegerMother
from object_mother_pattern.mothers.internet import SemanticVersionMother


@mark.unit_testing
def test_semantic_version_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = SemanticVersionMother.create()

        assert type(value) is str
        assert SemanticVersionValueObject(value=value).value == value


@mark.unit_testing
def test_semantic_version_mother_create_method_numbers_range() -> None:
    for _ in range(100):
        numbers = [int(number) for number in SemanticVersionMother.create().split('.')]

        assert len(numbers) == 3
        assert all(0 <= number <= 255 for number in numbers)


@mark.unit_testing
def test_semantic_version_mother_create_method_all_fixed_numbers() -> None:
    assert SemanticVersionMother.create(major=1, minor=2, patch=3) == '1.2.3'


@mark.unit_testing
def test_semantic_version_mother_create_method_minimum_numbers() -> None:
    assert SemanticVersionMother.create(major=0, minor=0, patch=0) == '0.0.0'


@mark.unit_testing
def test_semantic_version_mother_create_method_maximum_numbers() -> None:
    assert SemanticVersionMother.create(major=255, minor=255, patch=255) == '255.255.255'


@mark.unit_testing
def test_semantic_version_mother_create_method_major() -> None:
    value = SemanticVersionMother.create(major=7)

    assert value.split('.')[0] == '7'
    assert SemanticVersionValueObject(value=value).value == value


@mark.unit_testing
def test_semantic_version_mother_create_method_invalid_major_type() -> None:
    major = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SemanticVersionMother major <<<{major}>>> must be an integer. Got <<<{type(major).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SemanticVersionMother.create(major=major)


@mark.unit_testing
def test_semantic_version_mother_create_method_major_less_than_minimum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother major <<<-1>>> must be a positive or zero integer.'),
    ):
        SemanticVersionMother.create(major=-1)


@mark.unit_testing
def test_semantic_version_mother_create_method_major_greater_than_maximum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother major <<<256>>> must be lower than or equal to <<<255>>>.'),
    ):
        SemanticVersionMother.create(major=256)


@mark.unit_testing
def test_semantic_version_mother_create_method_minor() -> None:
    value = SemanticVersionMother.create(minor=7)

    assert value.split('.')[1] == '7'
    assert SemanticVersionValueObject(value=value).value == value


@mark.unit_testing
def test_semantic_version_mother_create_method_invalid_minor_type() -> None:
    minor = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SemanticVersionMother minor <<<{minor}>>> must be an integer. Got <<<{type(minor).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SemanticVersionMother.create(minor=minor)


@mark.unit_testing
def test_semantic_version_mother_create_method_minor_less_than_minimum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother minor <<<-1>>> must be a positive or zero integer.'),
    ):
        SemanticVersionMother.create(minor=-1)


@mark.unit_testing
def test_semantic_version_mother_create_method_minor_greater_than_maximum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother minor <<<256>>> must be lower than or equal to <<<255>>>.'),
    ):
        SemanticVersionMother.create(minor=256)


@mark.unit_testing
def test_semantic_version_mother_create_method_patch() -> None:
    value = SemanticVersionMother.create(patch=7)

    assert value.split('.')[2] == '7'
    assert SemanticVersionValueObject(value=value).value == value


@mark.unit_testing
def test_semantic_version_mother_create_method_invalid_patch_type() -> None:
    patch = IntegerMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SemanticVersionMother patch <<<{patch}>>> must be an integer. Got <<<{type(patch).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SemanticVersionMother.create(patch=patch)


@mark.unit_testing
def test_semantic_version_mother_create_method_patch_less_than_minimum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother patch <<<-1>>> must be a positive or zero integer.'),
    ):
        SemanticVersionMother.create(patch=-1)


@mark.unit_testing
def test_semantic_version_mother_create_method_patch_greater_than_maximum() -> None:
    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern='SemanticVersionMother patch <<<256>>> must be lower than or equal to <<<255>>>.'),
    ):
        SemanticVersionMother.create(patch=256)


@mark.unit_testing
def test_semantic_version_mother_create_method_value() -> None:
    value = SemanticVersionMother.create()

    assert SemanticVersionMother.create(value=value) == value


@mark.unit_testing
def test_semantic_version_mother_create_method_invalid_value_type() -> None:
    value = SemanticVersionMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'SemanticVersionMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        SemanticVersionMother.create(value=value)


@mark.unit_testing
def test_semantic_version_mother_create_method_invalid_value_format() -> None:
    value = SemanticVersionMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'SemanticVersionMother value <<<{value}>>> must use major.minor.patch format with non-negative ASCII integers and no leading zeros.'),  # noqa: E501
    ):  # fmt: skip
        SemanticVersionMother.create(value=value)


@mark.unit_testing
def test_semantic_version_mother_invalid_type_method() -> None:
    assert type(SemanticVersionMother.invalid_type()) is not str


@mark.unit_testing
def test_semantic_version_mother_invalid_value_method() -> None:
    value = SemanticVersionMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
