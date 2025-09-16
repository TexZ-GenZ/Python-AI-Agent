import os

def get_files_info(working_directory, directory="."):

    working_directory = os.path.abspath(working_directory) 
    full_path = os.path.abspath(os.path.join(working_directory,directory)) + os.sep

    if not full_path.startswith(working_directory + os.sep):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    dir_list = os.listdir(full_path)
    files_info = ""

    for entry in dir_list :
        try :
            file_name = entry
            file_path = full_path + os.sep + entry
            file_size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            files_info += f'- {file_name}: file_size={file_size} bytes, is_dir={is_dir}\n'
        except Exception as e :
            files_info += f'Error: {e}\n'
    
    return files_info.rstrip("\n")

