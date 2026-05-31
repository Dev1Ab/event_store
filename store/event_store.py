import json
import os
import uuid
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENT_LOG = os.path.join(BASE_DIR, "events.log")

# Map<id, {offset, length}>
index = {}

def ensure_log_exists():
    if not os.path.exists(EVENT_LOG):
        open(EVENT_LOG, "a").close()


def append_event(payload):
    """
    Append event to log and update in-memory index.
    """
    ensure_log_exists()

    event = {
        **payload,
        "id": str(uuid.uuid4()),
        "createdAt": datetime.now(timezone.utc).isoformat()
    }


    line = json.dumps(event, ensure_ascii=False) + "\n"

    offset = os.path.getsize(EVENT_LOG)

    with open(EVENT_LOG, "a", encoding="utf-8") as f:
        f.write(line)

    length = len(line.encode("utf-8"))

    index[event["id"]] = {
        "offset": offset,
        "length": length,
    }

    return event


def get_event(event_id):
    """
    Retrieve event using direct seek.
    """

    entry = index.get(event_id)

    if not entry:
        return None

    with open(EVENT_LOG, "rb") as f:
        f.seek(entry["offset"])

        data = f.read(entry["length"])

    return json.loads(data.decode("utf-8").strip())

def get_stats():
    ensure_log_exists()

    return {
        "total": len(index),
        "bytes": os.path.getsize(EVENT_LOG)
    }