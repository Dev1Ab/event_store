import json
import os

from .event_store import EVENT_LOG, index


def recover_index():
    """
    Rebuild in-memory index from events.log
    """

    if not os.path.exists(EVENT_LOG):
        print("Recovered 0 events")
        return

    index.clear()

    recovered_count = 0
    offset = 0

    with open(EVENT_LOG, "rb") as f:

        for line in f:

            try:
                decoded = line.decode("utf-8").strip()

                if not decoded:
                    continue

                event = json.loads(decoded)

                index[event["id"]] = {
                    "offset": offset,
                    "length": len(line),
                }

                recovered_count += 1

            except Exception:
                print(
                    f"Skipping corrupted record at offset {offset}"
                )

            offset += len(line)

    print(f"Recovered {recovered_count} events")