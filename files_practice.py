import json

# Write a file
with open("notes.txt", "w") as f:          # like try-with-resources in Java
    f.write("Day 2 notes\n")
    f.write("Tokens are pieces of text\n")

# Read a file
with open("notes.txt", "r") as f:
    content = f.read()
print(content)

# Save and load JSON (we'll use this to save chat history)
data = {"name": "Ravi", "skills": ["Java", "Python"]}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json", "r") as f:
    loaded = json.load(f)
print(loaded["skills"])

# Type hints (optional in Python, but they look like Java types)
def add(a: int, b: int) -> int:
    return a + b

def greet_all(names: list[str]) -> None:
    for n in names:
        print(f"Hi {n}")

print(add(2, 3))
greet_all(["Ravi", "Anil"])