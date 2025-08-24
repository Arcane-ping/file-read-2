import os

def process_file_with_error_handling():
    """
    Reads content from a user-specified file, modifies it, and writes the
    modified content to a new output file. Includes robust error handling
    for file-related operations.
    """
    input_filename = input("Please enter the name of the input file: ")
    output_filename = "modified_" + input_filename

    # --- Step 1: Read the file with error handling ---
    try:
        # 'with' statement ensures the file is properly closed even if errors occur
        with open(input_filename, 'r', encoding='utf-8') as infile:
            original_content = infile.read()
        print(f"\nSuccessfully read content from '{input_filename}'.")

        # --- Step 2: Modify the content ---
        # Example modification: Convert all text to uppercase and add a header
        modified_content = f"--- MODIFIED CONTENT START ---\n\n"
        modified_content += original_content.upper()
        modified_content += f"\n\n--- MODIFIED CONTENT END ---"
        print("Content modified (converted to uppercase and added header/footer).")

        # --- Step 3: Write the modified content to a new file ---
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write(modified_content)
        print(f"Successfully wrote modified content to '{output_filename}'.")

    except FileNotFoundError:
        # Handles the case where the specified input file does not exist
        print(f"Error 🚨: The file '{input_filename}' was not found.")
        print("Please ensure the file exists in the same directory as the script, or provide the full path.")
    except PermissionError:
        # Handles issues if the script doesn't have permissions to read/write files
        print(f"Error 🚨: Permission denied when trying to access '{input_filename}' or create '{output_filename}'.")
        print("Please check your file permissions.")
    except IOError as e:
        # Catches other input/output errors (e.g., disk full, file corrupted)
        print(f"Error 🚨: An I/O error occurred: {e}")
    except Exception as e:
        # Generic catch-all for any other unexpected errors
        print(f"An unexpected error occurred: {e}")

# Call the function to run the program
if __name__ == "__main__":
    # Create a dummy file for testing purposes if it doesn't exist
    test_file_name = "sample.txt"
    if not os.path.exists(test_file_name):
        with open(test_file_name, 'w', encoding='utf-8') as f:
            f.write("This is a sample file.\n")
            f.write("It contains some lines of text.\n")
            f.write("Let's see how the program modifies it!")
        print(f"Created a dummy file '{test_file_name}' for testing.")
        print(f"You can try entering '{test_file_name}' when prompted.\n")

    process_file_with_error_handling()
