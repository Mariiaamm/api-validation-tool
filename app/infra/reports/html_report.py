from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from app.models.report import TestReport

class HtmlReportGenerator:
    def __init__(self):
        template_dir = (Path(__file__).parent / "templates")
        self.environment = Environment(
            loader=FileSystemLoader(template_dir)
        )

    def generate(self, report: TestReport, output_path: str):
        template = self.environment.get_template("report.html")

        html = template.render(report = report)
        Path(output_path).write_text(html, encoding="utf-8")