import os
from google.genai import types

def write_file(working_directory, file_path, content):

    try:

        working_dir_abs = os.path.abspath(working_directory)
        full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if not os.path.commonpath([working_dir_abs, full_file_path]) == working_dir_abs:
            return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
        if os.path.isdir(full_file_path):
            return (f'Error: Cannot write to "{file_path}" as it is a directory')

        os.makedirs(os.path.dirname(full_file_path), exist_ok=True)

        with open(full_file_path, "w") as f:
            f.write(content)

        return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except:

        return ("Error: Unexpected error when trying to write file")

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates or overwrites with user-provided text to a file at a path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to create and/or write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
