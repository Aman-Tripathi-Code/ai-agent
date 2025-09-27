import os
def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    rel_file_path = os.path.join(working_directory,file_path)
    abs_file_path = os.path.abspath(rel_file_path)
    
    
    
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    file_par_dir = os.path.dirname(abs_file_path)
    path_exist = os.path.exists(file_par_dir)
    
    if not os.path.exists(abs_file_path):
        try:
            os.makedirs(file_par_dir, exist_ok=True)
        except Exception as e:
            return f"Error: creating directory: {e}"
    if os.path.exists(abs_file_path) and os.path.isdir(abs_file_path):
        return f'Error: "{file_path}" is a directory, not a file'
    
    try:
        
        with open(abs_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'