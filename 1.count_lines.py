filename = input("Enter file name: ")

try:
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        print(f"Total lines in '{filename}': {len(lines)}")
except FileNotFoundError:
    print("File not found! Please check the name or path.")
