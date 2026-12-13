import os

LINE = (
    "Congrats on presenting my idea at the all-hands — next time steal the "
    "final version, not my 2am draft with 'fix these numbers later' still "
    "in the speaker notes you read out loud."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
