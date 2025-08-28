filename = input("Enter the filename to read: ")

try:
    file = open(filename, "r")
    content = file.read()
    file.close()

    print("\n File read successfully!")
    print("Original Content:\n", content)

    # Modify the content (example: make it uppercase)
    modified = content.upper()

    # Write the modified content to a new file
    new_file = open("newfile.txt", "w")
    new_file.write(modified)
    new_file.close()

    print("\n Modified content has been saved into 'newfile.txt'.")

except FileNotFoundError:
    print("\n Error: The file does not exist.")
except:
    print("\n Error: Could not read the file.")
