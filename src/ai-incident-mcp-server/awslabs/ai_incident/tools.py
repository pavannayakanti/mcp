from awslabs.ai_incident.signals.cloudwatch import fetch_cloudwatch_signals
from awslabs.ai_incident.reasoning.rule_based import RuleBasedReasoner

reasoner = RuleBasedReasoner()


def fetch_incident_signals(context) -> dict:
    """
    Fetch incident signals from monitoring sources
    """
    if context.source == "cloudwatch":
        return fetch_cloudwatch_signals(context)

    return {
        "status": "error",
        "message": f"Unsupported source: {context.source}"
    }


def classify_incident(signals: dict) -> dict:
    """
    Classify incident using pluggable reasoning engine
    """
    return reasoner.reason(signals)
