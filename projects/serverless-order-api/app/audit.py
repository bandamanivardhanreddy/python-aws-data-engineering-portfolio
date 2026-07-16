from datetime import datetime, timezone
from decimal import Decimal
from typing import Any

import boto3

from app.config import get_settings


def _serialize(value: Any) -> Any:
    if isinstance(value, Decimal):
        return str(value)
    return value


def write_audit_event(event_type: str, entity_id: str, details: dict[str, Any]) -> None:
    settings = get_settings()
    if not settings.dynamodb_enabled:
        return

    table = boto3.resource("dynamodb", region_name=settings.aws_region).Table(
        settings.audit_table_name
    )
    timestamp = datetime.now(timezone.utc).isoformat()
    table.put_item(
        Item={
            "entity_id": entity_id,
            "event_time": timestamp,
            "event_type": event_type,
            "details": {k: _serialize(v) for k, v in details.items()},
        }
    )
