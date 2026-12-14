from dataclasses import asdict

def serialize_reports(reports):
    return list(map(asdict, reports))
