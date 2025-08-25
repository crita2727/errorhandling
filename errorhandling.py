def file_read_write():
    # Ask the user for the input filename
    input_file = input("Enter the filename to read from: ")

    try:
        # Try to open the file for reading
        with open(input_file, "r") as file:
            content = file.read()

        # Modify the content (example: make everything uppercase)
        modified_content = content.upper()

        # Ask for output filename
        output_file = input("Enter the filename to save the modified version: ")
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"✅ File has been read from '{input_file}' and written to '{output_file}' successfully.")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{input_file}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the function
file_read_write()
