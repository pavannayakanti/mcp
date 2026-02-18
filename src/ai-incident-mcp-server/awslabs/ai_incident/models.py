from pydantic import BaseModel
from datetime import datetime

class IncidentSignal(BaseModel):
    alarm_name: str
    resource: str
    timestamp: datetime

class IncidentContext(BaseModel):
    source: str
    account: str
    region: str
    signal: IncidentSignal
