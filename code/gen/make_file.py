
def make_file(file_name, file_list):
    """Takes in a file location, and list of strings and creates a file

    Args:
        file_name (str): name / location of file
        file_list (list): list of strings that make up file
    """

    with open(file_name, mode="w") as file:
        for index, str in enumerate(file_list):
            file.write(str)

            if index+1 != len(file_list):
                file.write('\n')

