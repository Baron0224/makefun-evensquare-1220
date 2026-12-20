import os

inp = "/input"
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    data = f.read()

total = 0
for tok in data.split():
    if tok[-1] & 1 == 0:  # last digit even -> integer even, sign irrelevant
        x = int(tok)
        total += x * x

os.makedirs("/output", exist_ok=True)
out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(os.path.join("/output", out), "w") as f:
    f.write(str(total) + "\n")
