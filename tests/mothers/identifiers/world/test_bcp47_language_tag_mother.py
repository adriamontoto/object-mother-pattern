from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.identifiers.world import Bcp47LanguageTagValueObject

from object_mother_pattern.mothers.identifiers.world import Bcp47LanguageTagMother
from object_mother_pattern.mothers.identifiers.world.utils import get_bcp47_language_subtags, get_iso3166_alpha2_codes


@mark.unit_testing
def test_bcp47_language_tag_mother_create_method_happy_path() -> None:
    for _ in range(100):
        value = Bcp47LanguageTagMother.create()

        assert type(value) is str
        assert Bcp47LanguageTagValueObject(value=value).value == value


@mark.unit_testing
def test_bcp47_language_tag_mother_language_method() -> None:
    value = Bcp47LanguageTagMother.language()

    assert value in get_bcp47_language_subtags()
    assert Bcp47LanguageTagValueObject(value=value).value == value


@mark.unit_testing
def test_bcp47_language_tag_mother_language_region_method() -> None:
    value = Bcp47LanguageTagMother.language_region()
    language, region = value.split('-')

    assert language in get_bcp47_language_subtags()
    assert region in get_iso3166_alpha2_codes()
    assert Bcp47LanguageTagValueObject(value=value).value == value


@mark.unit_testing
def test_get_bcp47_language_subtags_method_all_values_are_valid() -> None:
    subtags = get_bcp47_language_subtags()

    assert len(subtags) == len(set(subtags)) > 0
    for subtag in subtags:
        assert Bcp47LanguageTagValueObject(value=subtag).value == subtag


@mark.unit_testing
def test_get_iso3166_alpha2_codes_method_all_values_are_valid_language_tag_regions() -> None:
    for code in get_iso3166_alpha2_codes():
        assert Bcp47LanguageTagValueObject(value=f'es-{code}').value == f'es-{code}'


@mark.unit_testing
def test_bcp47_language_tag_mother_create_method_value() -> None:
    value = Bcp47LanguageTagMother.create()

    assert Bcp47LanguageTagMother.create(value=value) == value


@mark.unit_testing
def test_bcp47_language_tag_mother_create_method_invalid_value_type() -> None:
    value = Bcp47LanguageTagMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'Bcp47LanguageTagMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        Bcp47LanguageTagMother.create(value=value)


@mark.unit_testing
def test_bcp47_language_tag_mother_create_method_invalid_value_format() -> None:
    value = Bcp47LanguageTagMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'Bcp47LanguageTagMother value <<<{value}>>> is not a well-formed BCP 47 language tag.'),
    ):
        Bcp47LanguageTagMother.create(value=value)


@mark.unit_testing
def test_bcp47_language_tag_mother_invalid_type_method() -> None:
    assert type(Bcp47LanguageTagMother.invalid_type()) is not str


@mark.unit_testing
def test_bcp47_language_tag_mother_invalid_value_method() -> None:
    value = Bcp47LanguageTagMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()
