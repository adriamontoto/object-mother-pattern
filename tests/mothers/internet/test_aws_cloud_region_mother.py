from re import escape

from pytest import mark, raises as assert_raises

from object_mother_pattern.mothers.internet import AwsCloudRegionMother
from object_mother_pattern.mothers.internet.utils import get_aws_cloud_regions


@mark.unit_testing
def test_aws_cloud_region_mother_create_method_happy_path() -> None:
    value = AwsCloudRegionMother.create()
    aws_regions = get_aws_cloud_regions()

    assert type(value) is str
    assert value in aws_regions


@mark.unit_testing
def test_aws_cloud_region_mother_create_method_value() -> None:
    value = AwsCloudRegionMother.create()

    assert AwsCloudRegionMother.create(value=value) == value


@mark.unit_testing
def test_aws_cloud_region_mother_invalid_type_method() -> None:
    assert type(AwsCloudRegionMother.invalid_type()) is not str


@mark.unit_testing
def test_aws_cloud_region_mother_invalid_value_method() -> None:
    value = AwsCloudRegionMother.invalid_value()

    assert type(value) is str
    assert not value.isprintable()


@mark.unit_testing
def test_aws_cloud_region_mother_create_method_invalid_value_type() -> None:
    value = AwsCloudRegionMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'AwsCloudRegionMother value <<<{value}>>> must be a string. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        AwsCloudRegionMother.create(value=value)


@mark.unit_testing
def test_aws_cloud_region_mother_create_method_invalid_value_format() -> None:
    value = AwsCloudRegionMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'AwsCloudRegionMother value <<<{value}>>> is not a valid AWS cloud region.'),
    ):
        AwsCloudRegionMother.create(value=value)
