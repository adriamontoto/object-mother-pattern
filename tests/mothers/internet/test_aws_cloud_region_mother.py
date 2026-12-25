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
    with assert_raises(
        expected_exception=TypeError,
        match='AwsCloudRegionMother value must be a string.',
    ):
        AwsCloudRegionMother.create(value=AwsCloudRegionMother.invalid_type())
