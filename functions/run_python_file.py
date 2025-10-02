import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    rel_file_path = os.path.join(working_directory,file_path)
    abs_file_path = os.path.abspath(rel_file_path)
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    path_exist = os.path.exists(abs_file_path)
    
    if not path_exist:
        return f'Error: File "{file_path}" not found.'
    
    end_with_py = abs_file_path.endswith(".py")
    
    if not end_with_py:
        return f'Error: "{file_path}" is not a Python file.'
    
    
    try:
        result = subprocess.run(["uv", "run", abs_file_path] + args, timeout=30, capture_output=True,  text=True)
        exit_code = result.returncode
        exit_code_message = ""
        no_output_message = ""
        
        if exit_code != 0:
            exit_code_message = f"Process exited with code {exit_code}"
        if not result.stdout.strip() and not result.stderr.strip():
            no_output_message =  "No output produced."
        return f"STDOUT: {result.stdout} STDERR: {result.stderr}, {exit_code_message} {no_output_message} "
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)