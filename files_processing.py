#creating a simple file for like demo
sample_content = """welcome to plp"""

with open("sample.txt", "w") as f:
    f.write(sample_content)

print("created successfully!\n")

# main program

def file_processor():
    while True:
        filename = input("Enter the filename to read: ").strip()
        
        try:
            # Try to open and read the file
            with open(filename, 'r') as file:
                content = file.read()
            print(f"\nSuccessfully read '{filename}'")
            break       
        except FileNotFoundError:
            print(f"Error: The file '{filename}' does not exist. Please try again.")
 
    # Process the content
    print("\nProcessing file content...")
# Run the program
if __name__ == "__main__":
    file_processor()
