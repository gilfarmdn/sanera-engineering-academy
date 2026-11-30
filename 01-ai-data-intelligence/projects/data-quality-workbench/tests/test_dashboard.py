from data_quality_workbench.dashboard import render_html_report


def test_dashboard_contains_summary_and_escapes_untrusted_values(tmp_path):
    output = tmp_path / "report.html"
    render_html_report({
        "profile": {
            "row_count": 3,
            "column_count": 1,
            "duplicate_row_count": 0,
            "columns": {"<script>alert(1)</script>": {
                "dtype": "object", "missing_count": 0, "unique_count": 3
            }},
        },
        "validation": {"issue_count": 0, "issues": []},
        "analysis": {"issue_count": 0, "issues": []},
    }, output)
    content = output.read_text(encoding="utf-8")
    assert "Sanera Data Quality Workbench" in content
    assert "&lt;script&gt;" in content
    assert "<script>alert(1)</script>" not in content
