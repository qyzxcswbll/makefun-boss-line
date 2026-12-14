import os
line = "When you cc'd the whole department to ask why the report was late, I wanted to reply-all with your approval, timestamped three days after the deadline."
try:
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt", "w").write(line)
except OSError:
    pass
print(line)
