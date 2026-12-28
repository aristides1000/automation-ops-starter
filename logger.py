import json
import logging
import uuid
from datetime import datetime, timezone


def log_event(level: str, message: str, correlation_id: str | None = None, **meta):
    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level.upper(),
        "correlation_id": correlation_id or str(uuid.uuid4()),
        "message": message,
        **meta,
    }
    logging.warning(json.dumps(payload, ensure_ascii=False))


if __name__ == "__main__":
    log_event("info", "Pipeline ejecutado correctamente", workflow="invoice_sync", latency_ms=214)
