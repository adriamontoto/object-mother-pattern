from re import escape

from pytest import mark, raises as assert_raises
from value_object_pattern.usables.internet import HttpStatusCodeValueObject

from object_mother_pattern.mothers.internet import HttpStatusCodeMother


@mark.unit_testing
def test_http_status_code_mother_create_method_happy_path() -> None:
    value = HttpStatusCodeMother.create()

    assert type(value) is int
    assert 100 <= value <= 599
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_create_method_value() -> None:
    value = HttpStatusCodeMother.create()

    assert HttpStatusCodeMother.create(value=value) == value


@mark.unit_testing
def test_http_status_code_mother_create_method_invalid_value_type() -> None:
    value = HttpStatusCodeMother.invalid_type()

    with assert_raises(
        expected_exception=TypeError,
        match=escape(pattern=f'HttpStatusCodeMother value <<<{value}>>> must be an integer. Got <<<{type(value).__name__}>>> type.'),  # noqa: E501
    ):  # fmt: skip
        HttpStatusCodeMother.create(value=value)


@mark.unit_testing
def test_http_status_code_mother_create_method_invalid_value_format() -> None:
    value = HttpStatusCodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HttpStatusCodeMother value <<<{value}>>> must be between 100 and 599.'),
    ):
        HttpStatusCodeMother.create(value=value)


@mark.unit_testing
def test_http_status_code_mother_informational_method() -> None:
    value = HttpStatusCodeMother.informational()

    assert type(value) is int
    assert 100 <= value <= 199
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_successful_method() -> None:
    value = HttpStatusCodeMother.successful()

    assert type(value) is int
    assert 200 <= value <= 299
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_redirection_method() -> None:
    value = HttpStatusCodeMother.redirection()

    assert type(value) is int
    assert 300 <= value <= 399
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_client_error_method() -> None:
    value = HttpStatusCodeMother.client_error()

    assert type(value) is int
    assert 400 <= value <= 499
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_server_error_method() -> None:
    value = HttpStatusCodeMother.server_error()

    assert type(value) is int
    assert 500 <= value <= 599
    assert HttpStatusCodeValueObject(value=value).value == value


@mark.unit_testing
def test_http_status_code_mother_continue_method() -> None:
    value = HttpStatusCodeMother.continue_()

    assert value == 100
    assert HttpStatusCodeValueObject(value=value).value == 100


@mark.unit_testing
def test_http_status_code_mother_switching_protocols_method() -> None:
    value = HttpStatusCodeMother.switching_protocols()

    assert value == 101
    assert HttpStatusCodeValueObject(value=value).value == 101


@mark.unit_testing
def test_http_status_code_mother_processing_method() -> None:
    value = HttpStatusCodeMother.processing()

    assert value == 102
    assert HttpStatusCodeValueObject(value=value).value == 102


@mark.unit_testing
def test_http_status_code_mother_early_hints_method() -> None:
    value = HttpStatusCodeMother.early_hints()

    assert value == 103
    assert HttpStatusCodeValueObject(value=value).value == 103


@mark.unit_testing
def test_http_status_code_mother_upload_resumption_supported_method() -> None:
    value = HttpStatusCodeMother.upload_resumption_supported()

    assert value == 104
    assert HttpStatusCodeValueObject(value=value).value == 104


@mark.unit_testing
def test_http_status_code_mother_ok_method() -> None:
    value = HttpStatusCodeMother.ok()

    assert value == 200
    assert HttpStatusCodeValueObject(value=value).value == 200


@mark.unit_testing
def test_http_status_code_mother_created_method() -> None:
    value = HttpStatusCodeMother.created()

    assert value == 201
    assert HttpStatusCodeValueObject(value=value).value == 201


@mark.unit_testing
def test_http_status_code_mother_accepted_method() -> None:
    value = HttpStatusCodeMother.accepted()

    assert value == 202
    assert HttpStatusCodeValueObject(value=value).value == 202


@mark.unit_testing
def test_http_status_code_mother_non_authoritative_information_method() -> None:
    value = HttpStatusCodeMother.non_authoritative_information()

    assert value == 203
    assert HttpStatusCodeValueObject(value=value).value == 203


@mark.unit_testing
def test_http_status_code_mother_no_content_method() -> None:
    value = HttpStatusCodeMother.no_content()

    assert value == 204
    assert HttpStatusCodeValueObject(value=value).value == 204


@mark.unit_testing
def test_http_status_code_mother_reset_content_method() -> None:
    value = HttpStatusCodeMother.reset_content()

    assert value == 205
    assert HttpStatusCodeValueObject(value=value).value == 205


@mark.unit_testing
def test_http_status_code_mother_partial_content_method() -> None:
    value = HttpStatusCodeMother.partial_content()

    assert value == 206
    assert HttpStatusCodeValueObject(value=value).value == 206


@mark.unit_testing
def test_http_status_code_mother_multi_status_method() -> None:
    value = HttpStatusCodeMother.multi_status()

    assert value == 207
    assert HttpStatusCodeValueObject(value=value).value == 207


@mark.unit_testing
def test_http_status_code_mother_already_reported_method() -> None:
    value = HttpStatusCodeMother.already_reported()

    assert value == 208
    assert HttpStatusCodeValueObject(value=value).value == 208


@mark.unit_testing
def test_http_status_code_mother_im_used_method() -> None:
    value = HttpStatusCodeMother.im_used()

    assert value == 226
    assert HttpStatusCodeValueObject(value=value).value == 226


@mark.unit_testing
def test_http_status_code_mother_multiple_choices_method() -> None:
    value = HttpStatusCodeMother.multiple_choices()

    assert value == 300
    assert HttpStatusCodeValueObject(value=value).value == 300


@mark.unit_testing
def test_http_status_code_mother_moved_permanently_method() -> None:
    value = HttpStatusCodeMother.moved_permanently()

    assert value == 301
    assert HttpStatusCodeValueObject(value=value).value == 301


@mark.unit_testing
def test_http_status_code_mother_found_method() -> None:
    value = HttpStatusCodeMother.found()

    assert value == 302
    assert HttpStatusCodeValueObject(value=value).value == 302


@mark.unit_testing
def test_http_status_code_mother_see_other_method() -> None:
    value = HttpStatusCodeMother.see_other()

    assert value == 303
    assert HttpStatusCodeValueObject(value=value).value == 303


@mark.unit_testing
def test_http_status_code_mother_not_modified_method() -> None:
    value = HttpStatusCodeMother.not_modified()

    assert value == 304
    assert HttpStatusCodeValueObject(value=value).value == 304


@mark.unit_testing
def test_http_status_code_mother_use_proxy_method() -> None:
    value = HttpStatusCodeMother.use_proxy()

    assert value == 305
    assert HttpStatusCodeValueObject(value=value).value == 305


@mark.unit_testing
def test_http_status_code_mother_unused_method() -> None:
    value = HttpStatusCodeMother.unused()

    assert value == 306
    assert HttpStatusCodeValueObject(value=value).value == 306


@mark.unit_testing
def test_http_status_code_mother_temporary_redirect_method() -> None:
    value = HttpStatusCodeMother.temporary_redirect()

    assert value == 307
    assert HttpStatusCodeValueObject(value=value).value == 307


@mark.unit_testing
def test_http_status_code_mother_permanent_redirect_method() -> None:
    value = HttpStatusCodeMother.permanent_redirect()

    assert value == 308
    assert HttpStatusCodeValueObject(value=value).value == 308


@mark.unit_testing
def test_http_status_code_mother_bad_request_method() -> None:
    value = HttpStatusCodeMother.bad_request()

    assert value == 400
    assert HttpStatusCodeValueObject(value=value).value == 400


@mark.unit_testing
def test_http_status_code_mother_unauthorized_method() -> None:
    value = HttpStatusCodeMother.unauthorized()

    assert value == 401
    assert HttpStatusCodeValueObject(value=value).value == 401


@mark.unit_testing
def test_http_status_code_mother_payment_required_method() -> None:
    value = HttpStatusCodeMother.payment_required()

    assert value == 402
    assert HttpStatusCodeValueObject(value=value).value == 402


@mark.unit_testing
def test_http_status_code_mother_forbidden_method() -> None:
    value = HttpStatusCodeMother.forbidden()

    assert value == 403
    assert HttpStatusCodeValueObject(value=value).value == 403


@mark.unit_testing
def test_http_status_code_mother_not_found_method() -> None:
    value = HttpStatusCodeMother.not_found()

    assert value == 404
    assert HttpStatusCodeValueObject(value=value).value == 404


@mark.unit_testing
def test_http_status_code_mother_method_not_allowed_method() -> None:
    value = HttpStatusCodeMother.method_not_allowed()

    assert value == 405
    assert HttpStatusCodeValueObject(value=value).value == 405


@mark.unit_testing
def test_http_status_code_mother_not_acceptable_method() -> None:
    value = HttpStatusCodeMother.not_acceptable()

    assert value == 406
    assert HttpStatusCodeValueObject(value=value).value == 406


@mark.unit_testing
def test_http_status_code_mother_proxy_authentication_required_method() -> None:
    value = HttpStatusCodeMother.proxy_authentication_required()

    assert value == 407
    assert HttpStatusCodeValueObject(value=value).value == 407


@mark.unit_testing
def test_http_status_code_mother_request_timeout_method() -> None:
    value = HttpStatusCodeMother.request_timeout()

    assert value == 408
    assert HttpStatusCodeValueObject(value=value).value == 408


@mark.unit_testing
def test_http_status_code_mother_conflict_method() -> None:
    value = HttpStatusCodeMother.conflict()

    assert value == 409
    assert HttpStatusCodeValueObject(value=value).value == 409


@mark.unit_testing
def test_http_status_code_mother_gone_method() -> None:
    value = HttpStatusCodeMother.gone()

    assert value == 410
    assert HttpStatusCodeValueObject(value=value).value == 410


@mark.unit_testing
def test_http_status_code_mother_length_required_method() -> None:
    value = HttpStatusCodeMother.length_required()

    assert value == 411
    assert HttpStatusCodeValueObject(value=value).value == 411


@mark.unit_testing
def test_http_status_code_mother_precondition_failed_method() -> None:
    value = HttpStatusCodeMother.precondition_failed()

    assert value == 412
    assert HttpStatusCodeValueObject(value=value).value == 412


@mark.unit_testing
def test_http_status_code_mother_content_too_large_method() -> None:
    value = HttpStatusCodeMother.content_too_large()

    assert value == 413
    assert HttpStatusCodeValueObject(value=value).value == 413


@mark.unit_testing
def test_http_status_code_mother_uri_too_long_method() -> None:
    value = HttpStatusCodeMother.uri_too_long()

    assert value == 414
    assert HttpStatusCodeValueObject(value=value).value == 414


@mark.unit_testing
def test_http_status_code_mother_unsupported_media_type_method() -> None:
    value = HttpStatusCodeMother.unsupported_media_type()

    assert value == 415
    assert HttpStatusCodeValueObject(value=value).value == 415


@mark.unit_testing
def test_http_status_code_mother_range_not_satisfiable_method() -> None:
    value = HttpStatusCodeMother.range_not_satisfiable()

    assert value == 416
    assert HttpStatusCodeValueObject(value=value).value == 416


@mark.unit_testing
def test_http_status_code_mother_expectation_failed_method() -> None:
    value = HttpStatusCodeMother.expectation_failed()

    assert value == 417
    assert HttpStatusCodeValueObject(value=value).value == 417


@mark.unit_testing
def test_http_status_code_mother_im_a_teapot_method() -> None:
    value = HttpStatusCodeMother.im_a_teapot()

    assert value == 418
    assert HttpStatusCodeValueObject(value=value).value == 418


@mark.unit_testing
def test_http_status_code_mother_misdirected_request_method() -> None:
    value = HttpStatusCodeMother.misdirected_request()

    assert value == 421
    assert HttpStatusCodeValueObject(value=value).value == 421


@mark.unit_testing
def test_http_status_code_mother_unprocessable_content_method() -> None:
    value = HttpStatusCodeMother.unprocessable_content()

    assert value == 422
    assert HttpStatusCodeValueObject(value=value).value == 422


@mark.unit_testing
def test_http_status_code_mother_locked_method() -> None:
    value = HttpStatusCodeMother.locked()

    assert value == 423
    assert HttpStatusCodeValueObject(value=value).value == 423


@mark.unit_testing
def test_http_status_code_mother_failed_dependency_method() -> None:
    value = HttpStatusCodeMother.failed_dependency()

    assert value == 424
    assert HttpStatusCodeValueObject(value=value).value == 424


@mark.unit_testing
def test_http_status_code_mother_too_early_method() -> None:
    value = HttpStatusCodeMother.too_early()

    assert value == 425
    assert HttpStatusCodeValueObject(value=value).value == 425


@mark.unit_testing
def test_http_status_code_mother_upgrade_required_method() -> None:
    value = HttpStatusCodeMother.upgrade_required()

    assert value == 426
    assert HttpStatusCodeValueObject(value=value).value == 426


@mark.unit_testing
def test_http_status_code_mother_precondition_required_method() -> None:
    value = HttpStatusCodeMother.precondition_required()

    assert value == 428
    assert HttpStatusCodeValueObject(value=value).value == 428


@mark.unit_testing
def test_http_status_code_mother_too_many_requests_method() -> None:
    value = HttpStatusCodeMother.too_many_requests()

    assert value == 429
    assert HttpStatusCodeValueObject(value=value).value == 429


@mark.unit_testing
def test_http_status_code_mother_request_header_fields_too_large_method() -> None:
    value = HttpStatusCodeMother.request_header_fields_too_large()

    assert value == 431
    assert HttpStatusCodeValueObject(value=value).value == 431


@mark.unit_testing
def test_http_status_code_mother_unavailable_for_legal_reasons_method() -> None:
    value = HttpStatusCodeMother.unavailable_for_legal_reasons()

    assert value == 451
    assert HttpStatusCodeValueObject(value=value).value == 451


@mark.unit_testing
def test_http_status_code_mother_internal_server_error_method() -> None:
    value = HttpStatusCodeMother.internal_server_error()

    assert value == 500
    assert HttpStatusCodeValueObject(value=value).value == 500


@mark.unit_testing
def test_http_status_code_mother_not_implemented_method() -> None:
    value = HttpStatusCodeMother.not_implemented()

    assert value == 501
    assert HttpStatusCodeValueObject(value=value).value == 501


@mark.unit_testing
def test_http_status_code_mother_bad_gateway_method() -> None:
    value = HttpStatusCodeMother.bad_gateway()

    assert value == 502
    assert HttpStatusCodeValueObject(value=value).value == 502


@mark.unit_testing
def test_http_status_code_mother_service_unavailable_method() -> None:
    value = HttpStatusCodeMother.service_unavailable()

    assert value == 503
    assert HttpStatusCodeValueObject(value=value).value == 503


@mark.unit_testing
def test_http_status_code_mother_gateway_timeout_method() -> None:
    value = HttpStatusCodeMother.gateway_timeout()

    assert value == 504
    assert HttpStatusCodeValueObject(value=value).value == 504


@mark.unit_testing
def test_http_status_code_mother_http_version_not_supported_method() -> None:
    value = HttpStatusCodeMother.http_version_not_supported()

    assert value == 505
    assert HttpStatusCodeValueObject(value=value).value == 505


@mark.unit_testing
def test_http_status_code_mother_variant_also_negotiates_method() -> None:
    value = HttpStatusCodeMother.variant_also_negotiates()

    assert value == 506
    assert HttpStatusCodeValueObject(value=value).value == 506


@mark.unit_testing
def test_http_status_code_mother_insufficient_storage_method() -> None:
    value = HttpStatusCodeMother.insufficient_storage()

    assert value == 507
    assert HttpStatusCodeValueObject(value=value).value == 507


@mark.unit_testing
def test_http_status_code_mother_loop_detected_method() -> None:
    value = HttpStatusCodeMother.loop_detected()

    assert value == 508
    assert HttpStatusCodeValueObject(value=value).value == 508


@mark.unit_testing
def test_http_status_code_mother_not_extended_method() -> None:
    value = HttpStatusCodeMother.not_extended()

    assert value == 510
    assert HttpStatusCodeValueObject(value=value).value == 510


@mark.unit_testing
def test_http_status_code_mother_network_authentication_required_method() -> None:
    value = HttpStatusCodeMother.network_authentication_required()

    assert value == 511
    assert HttpStatusCodeValueObject(value=value).value == 511


@mark.unit_testing
def test_http_status_code_mother_invalid_type_method() -> None:
    assert type(HttpStatusCodeMother.invalid_type()) is not int


@mark.unit_testing
def test_http_status_code_mother_invalid_value_method() -> None:
    value = HttpStatusCodeMother.invalid_value()

    assert type(value) is int
    assert value < 100 or value > 599


@mark.unit_testing
def test_http_status_code_mother_invalid_value_method_is_rejected_by_value_object() -> None:
    value = HttpStatusCodeMother.invalid_value()

    with assert_raises(
        expected_exception=ValueError,
        match=escape(pattern=f'HttpStatusCodeValueObject value <<<{value}>>> must be between 100 and 599.'),
    ):
        HttpStatusCodeValueObject(value=value)
