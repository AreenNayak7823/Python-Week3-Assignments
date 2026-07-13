file1 = input("Enter first file name: ")
file2 = input("Enter second file name: ")
output_file = input("Enter output file name: ")

try:
    with open(file1, 'r', encoding='utf-8') as f1, open(file2, 'r', encoding='utf-8') as f2:
        data = f1.read() + "\n" + f2.read()

    with open(output_file, 'w', encoding='utf-8') as out:
        out.write(data)

    print(f" Files merged successfully into '{output_file}'")
except FileNotFoundError:
    print(" One or both files not found!")