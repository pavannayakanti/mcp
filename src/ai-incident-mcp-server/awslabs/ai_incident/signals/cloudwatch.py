from datetime import timedelta

def fetch_cloudwatch_signals(context) -> dict:
    end = context.signal.timestamp
    start = end - timedelta(minutes=15)

    return {
        "source": "cloudwatch",
        "alarm": context.signal.alarm_name,
        "resource": context.signal.resource,
        "time_window": f"{start} → {end}",
        "metrics": {
            "5xx_error_rate": "high",
            "latency_p95": "elevated"
        },
        "recent_events": [
            "New deployment detected",
            "Spike in downstream timeout errors"
        ]
    }
