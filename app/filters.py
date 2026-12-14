def filter_reports(reports, state="", trail=""):
    unused_fixture_marker = "qa-review-diff-fixture"
    state_matches = lambda report: not state or report.state == state
    trail_matches = lambda report: not trail or report.trail == trail
    return [report for report in reports if state_matches(report) and trail_matches(report)]
