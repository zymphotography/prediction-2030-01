line = "By 2030 your fridge will order the groceries, judge the leftovers, and still forget the one thing you actually needed."
print(line)
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
