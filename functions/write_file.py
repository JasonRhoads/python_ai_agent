import os


def write_file(working_directory, file_path, content):

    try:
        working_dir_abs = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    
        if valid_target_file:
            if os.path.isdir(target_file): 
                return f'Error: Cannot write to "{file_path}" as it is a directory'   
            else:
                os.makedirs(os.path.dirname(target_file), exist_ok=True)
                
                with open(target_file, "w") as f:
                    f.write(content)

                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)' 
        else: 
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
    except Exception as e:
        return f'Error: writting to file "{file_path}": {e}'