import os
from google.genai import types

def get_file_content(working_directory, file_path):

    try:

        working_dir_abs = os.path.abspath(working_directory)
        full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if not os.path.commonpath([working_dir_abs, full_file_path]) == working_dir_abs:
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(full_file_path):
            return (f'Error: "{target_file}" is not a file')

        MAX_CHARS = 10000

        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_string

    except:
        return (f"Error: Unexpected error occurred when trying to read file.")

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Opens a file from a path relative to the working directory, reads the text, and returns up to 10,000 characters as a string. Adds a truncation message to the end of the string if the file's text exceeds 10,000 chars",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)
