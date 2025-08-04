import os

folder = 'images'

# List all files inside the folder
files = os.listdir(folder)

# Go through each file and ask for a new name
for file in files:
    old_path = os.path.join(folder, file)
    print(f"Current file: {file}")

    # Ask user for new name
    new_name = input("New name (leave blank to skip): ").strip()

    if not new_name:
        continue

    name, ext = os.path.splitext(file)
    if not os.path.splitext(new_name)[1]:
        new_name += ext


    new_path = os.path.join(folder, new_name)

    # Rename the file
    os.rename(old_path, new_path)
    print(f"Renamed to: {new_name}")
