import os 

def make_file(file_name, file_list):
    """Takes in a file location, and list of strings and creates a file

    Args:
        file_name (str): name / location of file
        file_list (list): list of strings that make up file
    """

    ##if a folder does not exist, create it
    folder_list = file_name.split('\\')[0:-1]
    
    #get list of all folders (and the folder they are in)
    true_folder_list = []
    for folder_index, folder in enumerate(folder_list):
        if folder_index > 0:
            temp = ""
            for sur_folders in folder_list[0:folder_index]:
                temp = temp + sur_folders + "\\"
            temp = temp + folder
        else:
            temp = folder
        true_folder_list.append(temp)
    
    #create folder if it does not exist
    for folder in true_folder_list:
        if not os.path.exists(folder):
            os.mkdir(folder)


    #write the file
    with open(file_name, mode="w") as file:
        for index, str in enumerate(file_list):
            file.write(str)

            if index+1 != len(file_list):
                file.write('\n')

