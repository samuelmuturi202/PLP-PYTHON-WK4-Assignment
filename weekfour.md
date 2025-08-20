# File Read & Write Challenge 🖋️

A simple Python script that reads a text file, adds line numbers to each line, and writes the modified content to a new file. Includes error handling for common file-related issues.

## 🚀 Features

- ✅ Reads any text file provided by the user  
- ✅ Adds line numbers to each line (e.g., `1: Hello`)  
- ✅ Writes the result to a new output file  
- ❌ No functions used — pure procedural Python (great for beginners!)  
- 🔐 Error handling for:
  - File not found
  - Permission issues
  - Other unexpected errors

## 📥 How to Use

1. **Save the script** as `file_modifier.py` (or any name you like).
2. **Prepare a text file** (e.g., `input.txt`) in the same directory.
3. **Run the script**:

```bash
python file_modifier.py

⚠️ Error Messages
❌ Error: The file 'xxx' was not found. → Check the filename or path.
❌ Error: Permission denied when accessing the file(s). → Make sure you have read/write permissions.
❌ An unexpected error occurred: ... → General fallback for other issues.
🛠️ Requirements
Python 3.6 or higher
Read/write access to the working directory
💡 Customization Ideas
You can easily modify the script to:

Convert text to uppercase
Replace specific words
Reverse the lines
Count words or lines