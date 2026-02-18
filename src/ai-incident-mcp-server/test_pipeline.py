from datetime import datetime, timezone
from awslabs.ai_incident.models import IncidentContext, IncidentSignal
from awslabs.ai_incident.tools import fetch_incident_signals, classify_incident

incident = IncidentContext(
    source="cloudwatch",
    account="prod",
    region="ap-south-1",
    signal=IncidentSignal(
        alarm_name="High5XXErrors",
        resource="ecs-service/payment",
        timestamp=datetime.now(timezone.utc)
    )
)

signals = fetch_incident_signals(incident)
print("Signals:")
print(signals)

print("\nClassification:")
print(classify_incident(signals))
