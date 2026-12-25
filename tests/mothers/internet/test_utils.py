from pathlib import Path

from pytest import MonkeyPatch, mark

from object_mother_pattern.mothers.internet import AwsCloudRegionMother, DomainMother, HttpHttpsUrlMother
from object_mother_pattern.mothers.internet.utils import get_aws_cloud_regions, get_label_dict, get_tld_dict


@mark.unit_testing
def test_get_aws_cloud_regions_method_happy_path() -> None:
    regions = get_aws_cloud_regions()

    assert type(regions) is tuple
    assert len(regions) > 0
    assert all(type(region) is str for region in regions)
    assert all(region == region.strip().lower() for region in regions)
    assert all(region and not region.startswith('#') for region in regions)


@mark.unit_testing
def test_get_aws_cloud_regions_method_is_cached() -> None:
    assert get_aws_cloud_regions() is get_aws_cloud_regions()


@mark.unit_testing
def test_get_aws_cloud_regions_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_aws_cloud_regions.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_aws_cloud_regions()) > 0


@mark.unit_testing
def test_get_tld_dict_method_happy_path() -> None:
    tlds = get_tld_dict()

    assert type(tlds) is dict
    assert len(tlds) > 0
    for length, values in tlds.items():
        assert type(values) is tuple
        assert len(values) > 0
        assert all(len(value) == length for value in values)
        assert all(value == value.strip().lower() for value in values)
        assert all(not value.startswith('#') for value in values)


@mark.unit_testing
def test_get_tld_dict_method_is_cached() -> None:
    assert get_tld_dict() is get_tld_dict()


@mark.unit_testing
def test_get_tld_dict_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_tld_dict.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_tld_dict()) > 0


@mark.unit_testing
def test_get_label_dict_method_happy_path() -> None:
    labels = get_label_dict()

    assert type(labels) is dict
    assert len(labels) > 0
    for length, values in labels.items():
        assert type(values) is tuple
        assert len(values) > 0
        assert all(len(value) == length for value in values)
        assert all(value == value.strip().lower() for value in values)
        assert all(not value.startswith('#') for value in values)


@mark.unit_testing
def test_get_label_dict_method_is_cached() -> None:
    assert get_label_dict() is get_label_dict()


@mark.unit_testing
def test_get_label_dict_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_label_dict.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert len(get_label_dict()) > 0


@mark.unit_testing
def test_aws_cloud_region_mother_create_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_aws_cloud_regions.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert AwsCloudRegionMother.create()


@mark.unit_testing
def test_domain_mother_create_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_tld_dict.cache_clear()
    get_label_dict.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert DomainMother.create()


@mark.unit_testing
def test_http_https_url_mother_create_method_outside_project_root(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    get_tld_dict.cache_clear()
    get_label_dict.cache_clear()
    monkeypatch.chdir(tmp_path)

    assert HttpHttpsUrlMother.create(host_type='domain')
