import os
import subprocess


def run_python_file(working_directory, file_path, args=None):

    try:
        working_dir_abs = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    
        if valid_target_file:
            if os.path.isfile(target_file): 

                if target_file.endswith('.py'):
                    command = ["python", target_file]
                    if args:
                        command.extend(args)
                    
                    completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)

                    if completed_process.returncode != 0:
                        return f'Process exited with code {completed_process.returncode}'
                    
                    if completed_process.stderr == "" and completed_process.stdout == "":
                        return "No output produced"
                    else:
                        return f"STDOUT: {completed_process.stdout} \nSTDERR: {completed_process.stderr}"
                    

                    
                else:
                    return f'Error: "{file_path}" is not a Python file'
     
            else:
                return f'Error: "{file_path}" does not exist or is not a regular file'   
        else: 
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
    except Exception as e:
        return f"Error: executing Python file: {e}"