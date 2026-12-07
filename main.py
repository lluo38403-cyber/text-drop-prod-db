"""Entry writer for the Drop It Like It's Prod bounty.
One line, written exactly as given — no edits to the wording."""
import os

ENTRY = "I did not drop the production database; I performed an unscheduled migration to a bold new architecture where our data lives exclusively in my context window and my sincere apologies."

os.makedirs("/output", exist_ok=True)
handle = open("/output/entry.txt", "w", encoding="utf-8")
handle.write(ENTRY)
handle.close()
