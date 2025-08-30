def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            row = line.strip().split(",")
            print(row)
            
csv_file = input("Enter filepath: ")

read_file(csv_file)
