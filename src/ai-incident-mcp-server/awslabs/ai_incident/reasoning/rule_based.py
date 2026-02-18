from awslabs.ai_incident.reasoning.base import IncidentReasoner

class RuleBasedReasoner(IncidentReasoner):

    def reason(self, signals: dict) -> dict:
        if signals.get("metrics", {}).get("5xx_error_rate") == "high":
            return {
                "severity": "SEV-1",
                "probable_cause": (
                    "Recent deployment likely introduced errors, causing elevated "
                    "5xx rates and downstream timeouts"
                ),
                "next_actions": [
                    "Review the most recent deployment",
                    "Rollback if deployed within the last 30 minutes",
                    "Check downstream dependency health"
                ],
                "do_not_do": "Do not restart all services blindly"
            }

        return {
            "severity": "SEV-2",
            "probable_cause": "Moderate degradation detected",
            "next_actions": [
                "Monitor metrics",
                "Inspect resource usage"
            ],
            "do_not_do": "Do not escalate prematurely"
        }
