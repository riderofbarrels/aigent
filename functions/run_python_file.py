import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):

    try:

        working_dir_abs = os.path.abspath(working_directory)
        full_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        if not os.path.commonpath([working_dir_abs, full_file_path]) == working_dir_abs:
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(full_file_path):
            return (f'Error: "{file_path}" does not exist or is not a regular file')
        if not file_path.endswith(".py"):
            return (f'Error: "{file_path}" is not a Python file')

        command = ["python", full_file_path]

        if args != None:
            command.extend(args)

        completedProcessObject = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)

        output_string = ""

        if completedProcessObject.returncode != 0:
            output_string = output_string + "Process exited with code X"
        elif completedProcessObject.stdout == None and completedProcessObject.stderr == None:
            output_string = output_string + "No output produced"
        else:
            output_string = output_string + f"STDOUT: {completedProcessObject.stdout}STDERR: {completedProcessObject.stderr}"

        return output_string

    except:
        return (f"Error: executing Python file")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file specifed by the user using any optional arguments provided by the user",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to to run (including the file name), relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Extra variable arguments provided to the function being called beyond the file to run"
            )
        },
        required=["file_path"],
    ),
)
