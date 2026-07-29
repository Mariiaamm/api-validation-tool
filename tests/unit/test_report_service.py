from app.application.services.report_service import ReportService

def test_create_passed_report(test_result):
    service = ReportService()

    report = service.create_report(test_result)

    assert report.test_id == test_result.test_id
    assert report.test_name == test_result.test_name
    assert report.status == "PASSED"
    assert report.execution_time_ms == 350
    assert len(report.validations) == 5

def test_create_failed_report(test_result):
    test_result.passed = False
    service = ReportService()

    report = service.create_report(test_result)

    assert report.status == "FAILED"

def test_validation_summary_mapping(test_result):
    service = ReportService()

    report = service.create_report(test_result)

    assert len(report.validations) == len(test_result.validations)

    for original, summary in zip(
        test_result.validations, 
        report.validations
    ):
        assert summary.validation == original.validator
        assert summary.passed == original.passed
        assert summary.message == original.message


