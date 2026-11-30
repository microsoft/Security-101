
def classify_incident(incident):
    """Classify an incident by its CIA triad impacts."""
    impacts = []

    if incident["unauthorized_read"]:
        impacts.append("Confidentiality")

    if incident["unauthorized_change"]:
        impacts.append("Integrity")

    if incident["service_unavailable"]:
        impacts.append("Availability")

    return impacts


# Small fictional local fixtures
SCENARIOS = {
    "unauthorized_read": {
        "unauthorized_read": True,
        "unauthorized_change": False,
        "service_unavailable": False,
    },
    "altered_records": {
        "unauthorized_read": False,
        "unauthorized_change": True,
        "service_unavailable": False,
    },
    "service_outage": {
        "unauthorized_read": False,
        "unauthorized_change": False,
        "service_unavailable": True,
    },
    "multiple_impacts": {
        "unauthorized_read": True,
        "unauthorized_change": True,
        "service_unavailable": True,
    },
}


if __name__ == "__main__":
    for name, incident in SCENARIOS.items():
        print(f"{name}: {classify_incident(incident)}")
