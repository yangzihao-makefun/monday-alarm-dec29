# A Monday disaster in one line, 160 characters at most:
# alarm gone, keys hiding, coffee drunk at a run. Three small
# humiliations stacked fast read funnier than one big excuse.
# Draft note: "powered only by spite" is the landing; moving
# the coffee after it would steal the punchline.

import os

line = (
    "Monday ate my alarm, my keys hid in yesterday's coat, and "
    "I arrived powered only by spite and a coffee I drank "
    "while running."
)

assert len(line) <= 160
assert line.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)

# Revision: checked the 160 cap with room to spare and kept
# the three humiliations in alarm-keys-coffee order.
