def read_file(filename):
    try:
        with open(filename, 'r') as file:
            print("\n----- FILE CONTENT -----")
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print("An error occurred:", e)

filename = input("Enter file name (with .txt or .csv): ")
read_file(filename)
