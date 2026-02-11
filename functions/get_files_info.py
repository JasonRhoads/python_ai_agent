import os

def get_files_info(working_directory, directory="."):

    working_dir_abs = os.path.abspath(working_directory)

    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if valid_target_dir:
        directories = os.listdir(target_dir)
        dir_strings = ""
        for dir in directories:
            item_path = os.path.join(target_dir, dir)
            dir_strings += f"- {dir}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}\n"
        return dir_strings
    else:
      
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

  # if os.path.isDir(directory):
        #     return directory
        # else:
        #     return f'Error: "{directory}" is not a directory'