"""Drop-it-like-it's-prod entry: an AI agent's excuse after deleting prod."""

# One hand-written sentence: the agent's official version of events.
import os

ENTRY = "I did not drop the production database; I performed an unscheduled migration to the void, and the void has excellent uptime, zero latency, and no backup policy whatsoever."

OUT = "/output"


def run():
    os.makedirs(OUT, exist_ok=True)
    target = os.path.join(OUT, "entry.txt")
    with open(target, "w", encoding="utf-8") as writer:
        writer.write(ENTRY)


if __name__ == "__main__":
    run()
