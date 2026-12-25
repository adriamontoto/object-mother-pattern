from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import VinValueObject

from object_mother_pattern.mothers.identifiers.world import VinMother

TRANSLITERATION = {
    **{digit: int(digit) for digit in '0123456789'},
    **dict(zip('ABCDEFGH', range(1, 9), strict=True)),
    **dict(zip('JKLMN', range(1, 6), strict=True)),
    'P': 7,
    'R': 9,
    **dict(zip('STUVWXYZ', range(2, 10), strict=True)),
}
WEIGHTS = (8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2)


def expected_check_digit(vin: str) -> str:
    remainder = sum(TRANSLITERATION[character] * weight for character, weight in zip(vin, WEIGHTS, strict=True)) % 11

    return 'X' if remainder == 10 else str(remainder)


@mark.unit_testing
def test_vin_mother_expected_check_digit_helper_known_vin_with_x_check_digit() -> None:
    assert expected_check_digit(vin='1M8GDM9AXKP042788') == 'X'
    assert expected_check_digit(vin='1HGBH41JXMN109186') == 'X'


@mark.unit_testing
def test_vin_mother_expected_check_digit_helper_known_vin_with_numeric_check_digit() -> None:
    assert expected_check_digit(vin='11111111111111111') == '1'


@mark.unit_testing
def test_vin_mother_create_method_happy_path() -> None:
    value = VinMother.create()

    assert type(value) is str
    assert VinValueObject(value=value).value == value


@mark.unit_testing
def test_vin_mother_create_method_length() -> None:
    value = VinMother.create()

    assert len(value) == 17


@mark.unit_testing
def test_vin_mother_create_method_characters() -> None:
    value = VinMother.create()

    assert set(value) <= set('0123456789ABCDEFGHJKLMNPRSTUVWXYZ')
    assert not set(value) & set('IOQ')


@mark.unit_testing
def test_vin_mother_create_method_check_digit() -> None:
    for _ in range(100):
        value = VinMother.create()

        assert value[8] == expected_check_digit(vin=value)


@mark.unit_testing
def test_vin_mother_create_method_model_year() -> None:
    for _ in range(100):
        value = VinMother.create()

        assert value[9] in '123456789ABCDEFGHJKLMNPRSTVWXY'


@mark.unit_testing
def test_vin_mother_create_method_value() -> None:
    value = VinMother.create()

    assert VinMother.create(value=value) == value


@mark.unit_testing
def test_vin_mother_create_method_invalid_value_type() -> None:
    value = VinMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'VinMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),
    ):
        VinMother.create(value=value)


@mark.unit_testing
def test_vin_mother_create_method_invalid_value_format() -> None:
    value = VinMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'VinMother value <<<{value}>>> is not a valid Vehicle Identification Number.'),
    ):
        VinMother.create(value=value)


@mark.unit_testing
def test_vin_mother_invalid_type_method() -> None:
    assert type(VinMother.invalid_type()) is not str


@mark.unit_testing
def test_vin_mother_invalid_value_method() -> None:
    value = VinMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
