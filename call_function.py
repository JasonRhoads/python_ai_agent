from google.genai import types

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path that the file is in, relative to the working directory (default is the working directory itself)"
            )
        },
        required=["file_path"],
    ),
) 

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An array of string items",
                items=types.Schema(
                    type=types.Type.STRING,
                ),
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path that the file is in, relative to the working directory (default is the working directory itself)"
            )
        },
        required=["file_path"],
    ),
) 

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The working directory to start at (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path that the file is in, relative to the working directory (default is the working directory itself)"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file."
            )
        },
        required=["file_path", "content"],
    ),
) 

available_functions = types.Tool(
    function_declarations=[schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file]
)


def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
    
    function_map = {
        "get_file_content": get_file_content,
        "get_files_info"  : get_files_info,
        "run_python_file" : run_python_file,
        "write_file" : write_file
    }

    function_name = function_call.name or ""
    if function_name in function_map:
        args = dict(function_call.args) if function_call.args else {}
        args["working_directory"] = "./calculator"
        function_result = function_map[function_name](**args)
        
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
    else:
        return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"},
            )
        ],
)