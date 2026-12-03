"""Self-contained HTML quality dashboard renderer."""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any


def render_html_report(report: dict[str, Any], output_path: str | Path) -> Path:
    """Write a dependency-free HTML dashboard from a JSON-compatible report."""
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    profile = report.get("profile", {})
    validation = report.get("validation", {})
    analysis = report.get("analysis", {})
    source = report.get("source", {"type": "unknown"})
    source_label = html.escape(str(source.get("type", "unknown")))
    source_detail = html.escape(
        str(source.get("table") or source.get("path") or "source not specified")
    )
    profile_rows = []
    for name, details in profile.get("columns", {}).items():
        profile_rows.append(
            "<tr>"
            f"<td>{html.escape(str(name))}</td>"
            f"<td>{html.escape(str(details.get('dtype', '')))}</td>"
            f"<td>{details.get('missing_count', 0)}</td>"
            f"<td>{details.get('unique_count', 0)}</td>"
            f"<td>{html.escape(str(details.get('min', '—')))}</td>"
            f"<td>{html.escape(str(details.get('max', '—')))}</td>"
            "</tr>"
        )

    issue_rows = []
    all_issues = validation.get("issues", []) + analysis.get("issues", [])
    for issue in all_issues:
        issue_rows.append(
            "<tr>"
            f"<td>{html.escape(str(issue.get('code', '')))}</td>"
            f"<td>{html.escape(str(issue.get('column', '')))}</td>"
            f"<td>{html.escape(str(issue.get('row', '—')))}</td>"
            f"<td>{html.escape(str(issue.get('value', '—')))}</td>"
            f"<td>{html.escape(str(issue.get('message', issue.get('code', ''))))}</td>"
            "</tr>"
        )

    payload = html.escape(json.dumps(report, indent=2, ensure_ascii=False))
    validation_count = validation.get("issue_count", 0)
    analysis_count = analysis.get("issue_count", 0)
    document = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sanera Data Quality Dashboard</title>
<style>
:root {{ color-scheme: light; font-family: Inter, Segoe UI, sans-serif; }}
body {{ margin: 0; background: #f4f6fa; color: #172033; }}
main {{ max-width: 1100px; margin: 36px auto; padding: 0 20px; }}
h1 {{ margin-bottom: 6px; }} .muted {{ color: #64748b; }}
.cards {{ display: grid; grid-template-columns: repeat(auto-fit,minmax(160px,1fr)); gap: 12px; margin: 24px 0; }}
.card, section {{ background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 18px; }}
.metric {{ font-size: 28px; font-weight: 700; margin-top: 8px; }}
section {{ margin: 16px 0; overflow-x: auto; }}
table {{ border-collapse: collapse; width: 100%; font-size: 14px; }}
th,td {{ padding: 10px; border-bottom: 1px solid #e2e8f0; text-align: left; }}
th {{ background: #f8fafc; }} pre {{ overflow: auto; white-space: pre-wrap; }}
</style>
</head>
<body><main>
<h1>Sanera Data Quality Workbench</h1>
<p class="muted">Source: {source_label} · {source_detail}</p>
<p class="muted">Generated quality report — review findings before applying data changes.</p>
<div class="cards">
<div class="card">Rows<div class="metric">{profile.get('row_count', 0)}</div></div>
<div class="card">Columns<div class="metric">{profile.get('column_count', 0)}</div></div>
<div class="card">Duplicate rows<div class="metric">{profile.get('duplicate_row_count', 0)}</div></div>
<div class="card">Schema issues<div class="metric">{validation_count}</div></div>
<div class="card">Analysis findings<div class="metric">{analysis_count}</div></div>
</div>
<section><h2>Column profile</h2><table><thead><tr>
<th>Column</th><th>Type</th><th>Missing</th><th>Unique</th><th>Min</th><th>Max</th>
</tr></thead><tbody>{''.join(profile_rows)}</tbody></table></section>
<section><h2>Detected issues</h2><table><thead><tr>
<th>Code</th><th>Column</th><th>CSV row</th><th>Value</th><th>Finding</th>
</tr></thead><tbody>{''.join(issue_rows) or '<tr><td colspan="5">No findings</td></tr>'}</tbody></table></section>
<section><h2>Full report data</h2><details><summary>Show JSON payload</summary><pre>{payload}</pre></details></section>
</main></body></html>"""
    destination.write_text(document, encoding="utf-8")
    return destination
