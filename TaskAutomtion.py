import os

folder = "SampleFiles"

if not os.path.exists(folder):
    os.mkdir(folder)

for i in range(1, 6):
    filename = os.path.join(folder, f"file{i}.txt")
    with open(filename, "w") as file:
        file.write(f"This is file number {i}.")

print("Task completed successfully!")
print("5 text files created inside the SampleFiles folder.")