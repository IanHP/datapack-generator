


def main(num, main_page):
    """Adds the item code to main
    """

    main_page.append("\n")

    #each item held
    main_page.append("#each item held")
    for st_index in range(1, num+1):
        main_page.append("execute as @a[nbt={SelectedItem:{tag:{itm:" + str(st_index) + "}}}] at @s run function main:it_dur/" + str(st_index))
    
    #item outside of being held 
    main_page.append("\n\n#item not being held")
 
    return main_page