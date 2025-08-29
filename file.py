def read_and_modify_file():
    # Ask user for input filename
    filename = input("Enter the name of the file to read: ")

    try:
        # Try to open and read the file
        with open(filename, 'r') as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new filename for output
        new_filename = "modified_" + filename

        # Write modified content to new file
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"✅ File processed successfully. Modified content saved to '{new_filename}'.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Run the function
read_and_modify_file()
