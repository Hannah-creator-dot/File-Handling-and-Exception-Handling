# file_handler.py

def modify_content(text):
    """
    Function to modify file content.
    Example: Convert all text to uppercase.
    """
    return text.upper()


def main():
    try:
        # Ask user for filename
        filename = input("Enter the name of the file to read: ")

        # Open file for reading
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify content
        modified_content = modify_content(content)

        # Write to new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
