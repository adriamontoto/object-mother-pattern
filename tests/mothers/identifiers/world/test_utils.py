from pathlib import Path

from pytest import MonkeyPatch, mark
from value_object_pattern.usables.identifiers.world import (
    CountryTldValueObject,
    Iso3166Alpha2CodeValueObject,
    Iso3166Alpha3CodeValueObject,
    Iso3166NumericCodeValueObject,
    PhoneCodeValueObject,
)

from object_mother_pattern.mothers.identifiers.world.utils import (
    get_country_tlds,
    get_iso3166_alpha2_codes,
    get_iso3166_alpha3_codes,
    get_iso3166_numeric_codes,
    get_phone_codes,
)


@mark.unit_testing
def test_get_iso3166_alpha2_codes_method_happy_path() -> None:
    codes = get_iso3166_alpha2_codes()

    assert type(codes) is tuple
    assert len(codes) > 0
    assert len(codes) == len(set(codes))
    assert all(type(code) is str for code in codes)
    assert all(code == code.strip().upper() for code in codes)
    assert all(code and not code.startswith('#') for code in codes)


@mark.unit_testing
def test_get_iso3166_alpha2_codes_method_all_values_are_valid() -> None:
    for code in get_iso3166_alpha2_codes():
        assert Iso3166Alpha2CodeValueObject(value=code).value == code


@mark.unit_testing
def test_get_iso3166_alpha2_codes_method_is_cached() -> None:
    assert get_iso3166_alpha2_codes() is get_iso3166_alpha2_codes()


@mark.unit_testing
def test_get_iso3166_alpha2_codes_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_iso3166_alpha2_codes.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_iso3166_alpha2_codes()) > 0


@mark.unit_testing
def test_get_iso3166_alpha3_codes_method_happy_path() -> None:
    codes = get_iso3166_alpha3_codes()

    assert type(codes) is tuple
    assert len(codes) > 0
    assert len(codes) == len(set(codes))
    assert all(type(code) is str for code in codes)
    assert all(code == code.strip().upper() for code in codes)
    assert all(code and not code.startswith('#') for code in codes)


@mark.unit_testing
def test_get_iso3166_alpha3_codes_method_all_values_are_valid() -> None:
    for code in get_iso3166_alpha3_codes():
        assert Iso3166Alpha3CodeValueObject(value=code).value == code


@mark.unit_testing
def test_get_iso3166_alpha3_codes_method_is_cached() -> None:
    assert get_iso3166_alpha3_codes() is get_iso3166_alpha3_codes()


@mark.unit_testing
def test_get_iso3166_alpha3_codes_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_iso3166_alpha3_codes.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_iso3166_alpha3_codes()) > 0


@mark.unit_testing
def test_get_iso3166_numeric_codes_method_happy_path() -> None:
    codes = get_iso3166_numeric_codes()

    assert type(codes) is tuple
    assert len(codes) > 0
    assert len(codes) == len(set(codes))
    assert all(type(code) is int for code in codes)
    assert all(1 <= code <= 999 for code in codes)


@mark.unit_testing
def test_get_iso3166_numeric_codes_method_all_values_are_valid() -> None:
    for code in get_iso3166_numeric_codes():
        assert Iso3166NumericCodeValueObject(value=code).value == code


@mark.unit_testing
def test_get_iso3166_numeric_codes_method_is_cached() -> None:
    assert get_iso3166_numeric_codes() is get_iso3166_numeric_codes()


@mark.unit_testing
def test_get_iso3166_numeric_codes_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_iso3166_numeric_codes.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_iso3166_numeric_codes()) > 0


@mark.unit_testing
def test_get_country_tlds_method_happy_path() -> None:
    tlds = get_country_tlds()

    assert type(tlds) is tuple
    assert len(tlds) > 0
    assert len(tlds) == len(set(tlds))
    assert all(type(tld) is str for tld in tlds)
    assert all(tld == tld.strip().lower() for tld in tlds)
    assert all(tld.startswith('.') and len(tld) == 3 for tld in tlds)


@mark.unit_testing
def test_get_country_tlds_method_all_values_are_valid() -> None:
    for tld in get_country_tlds():
        assert CountryTldValueObject(value=tld).value == tld.lstrip('.')


@mark.unit_testing
def test_get_country_tlds_method_is_cached() -> None:
    assert get_country_tlds() is get_country_tlds()


@mark.unit_testing
def test_get_country_tlds_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_country_tlds.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_country_tlds()) > 0


@mark.unit_testing
def test_get_phone_codes_method_happy_path() -> None:
    phone_codes = get_phone_codes()

    assert type(phone_codes) is tuple
    assert len(phone_codes) > 0
    assert len(phone_codes) == len(set(phone_codes))
    assert all(type(phone_code) is str for phone_code in phone_codes)
    assert all(phone_code.startswith('+') and phone_code[1:].isdigit() for phone_code in phone_codes)


@mark.unit_testing
def test_get_phone_codes_method_all_values_are_valid() -> None:
    for phone_code in get_phone_codes():
        assert PhoneCodeValueObject(value=phone_code).value == phone_code.lstrip('+')


@mark.unit_testing
def test_get_phone_codes_method_is_cached() -> None:
    assert get_phone_codes() is get_phone_codes()


@mark.unit_testing
def test_get_phone_codes_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_phone_codes.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_phone_codes()) > 0
