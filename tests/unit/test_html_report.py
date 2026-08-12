from pathlib import Path
from app.infra.reports.html_report import HtmlReportGenerator

def test_generate_html_report(tmp_path, report):
    generator = HtmlReportGenerator()
    output = tmp_path / "report.html"

    generator.generate(
        report, 
        output
    )

    assert output.exists()
    html = output.read_text(encoding="utf-8")

    assert "API Validation Report" in html
    assert report.test_name in html