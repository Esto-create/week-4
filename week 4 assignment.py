import os

def process_file_with_error_handling():
    """
    Prompts the user for an input filename, handles potential errors,
    reads the file, modifies its content, and writes the result to a new file.
    """
    # 1. Error Handling : Ask the user for a filename
    input_filename = input("Please enter the name of the file to read: ")
    output_filename = "modified_" + input_filename

    try:
        # Check if the file exists before attempting to open
        if not os.path.exists(input_filename):
            raise FileNotFoundError(f"Error: The file '{input_filename}' was not found.")

        # 2. File Read : Read the file
        with open(input_filename, 'r') as file:
            original_content = file.read()
        
        print(f"\nSuccessfully read content from '{input_filename}'.")
        print("--- Original Content ---")
        print(original_content)
        print("------------------------")

        # Modify the content (Example modification: convert to uppercase and add a header)
        modified_content = f"--- MODIFIED CONTENT ---\n"
        modified_content += original_content.upper()
        modified_content += "\n--- END OF MODIFIED FILE ---"

        # 2. File Read & Write Challenge: Write the modified version to a new file
        with open(output_filename, 'w') as new_file:
            new_file.write(modified_content)
        
        print(f"\nSuccessfully wrote the modified content to '{output_filename}'.")
        print("--- Modified Content ---")
        print(modified_content)
        print("------------------------")

    # Error Handling Lab: Handle errors
    except FileNotFoundError as e:
        print(f"File Error: {e}")
        print("Please ensure the file is in the same directory as the script or provide the full path.")
    except PermissionError:
        print(f"Permission Error: Could not read or write the file. Check your file permissions.")
    except IOError as e:
        # Catches other I/O related errors
        print(f"I/O Error: An unexpected error occurred during file operation: {e}")
    except Exception as e:
        # General catch-all for any unforeseen errors
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    # Setup: Create a dummy input file for testing purposes if it doesn't exist
    test_file_name = "input.txt"
    if not os.path.exists(test_file_name):
        with open(test_file_name, 'w') as f:
            f.write("This is a test line.\n")
            f.write("Line two for reading and processing.")
        print(f"A test file named '{test_file_name}' has been created for demonstration.")
        print("Run the program again and use 'input.txt' as the filename.")
        print("-" * 30)

    process_file_with_error_handling()