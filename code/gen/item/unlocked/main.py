


def main(num, main_page):
    """Adds the item code to main
    """

    main_page.append("\n")

    #each item held
    main_page.append("#each item held and not held")
    for st_index in range(1, num+1):
        main_page.append("execute as @a at @s run function main:it_dur/" + str(st_index))
    
    #item outside of being held 
    main_page.append("\n\n#global item code\n\n")
 
    return main_page