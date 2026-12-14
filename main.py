import os

line = "You moved my deadline up in the doc, down in the meeting, and sideways in Slack, so I delivered it in all three directions."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass

print(line)
