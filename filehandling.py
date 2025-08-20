# Ask user for input and output filenames
input_file = input("Enter the name of the file to read: ").strip()
output_file = input("Enter the name of the file to write to: ").strip()

try:
    # Open and read the input file
    infile = open(input_file, 'r', encoding='utf-8')
    content = infile.read()
    infile.close()

    # Modify content: Add line numbers
    lines = content.splitlines()  # Split into lines
    numbered_lines = []
    for i in range(len(lines)):
        numbered_lines.append(f"{i+1}: {lines[i]}")
    
    modified_content = "\n".join(numbered_lines)

    # Write modified content to the output file
    outfile = open(output_file, 'w', encoding='utf-8')
    outfile.write(modified_content)
    outfile.close()

    # Success message
    print(f"✅ Successfully wrote modified content to '{output_file}'")

except FileNotFoundError:
    print(f"❌ Error: The file '{input_file}' was not found.")
except PermissionError:
    print(f"❌ Error: Permission denied when accessing the file(s).")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")