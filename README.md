# File Handling & Exception Handling Project

This project demonstrates **file handling** and **exception handling** in Python.

## Description
The program:
1. Prompts the user for a filename.
2. Reads the content of the file.
3. Modifies the content (converts to uppercase).
4. Writes the modified content into a new file named `modified_<filename>`.
5. Handles errors such as:
   - File not found
   - Permission denied
   - Other unexpected errors

## How to Run
1. Make sure you have Python installed.
2. Run the script in your terminal:

```bash
python file_handler.py
```

3. Enter the filename of the file you want to read.

## Example
If `sample.txt` contains:
```
Hello world
This is a test.
```

Running the program:
```
Enter the name of the file to read: sample.txt
Modified file saved as: modified_sample.txt
```

The file `modified_sample.txt` will contain:
```
HELLO WORLD
THIS IS A TEST.
```

## Author
Generated as part of a Python assignment on File Handling and Exception Handling.
