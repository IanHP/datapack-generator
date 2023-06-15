


def main(num, main_page):
    """Adds the item code to main
    """

    main_page.append("\n")

    #each item held
    main_page.append("#main item code, when player has it")
    for st_index in range(1, num+1):
        main_page.append("execute as @a[tag=itm" + str(st_index) + "] at @s run function main:it_dur/" + str(st_index))
    main_page.append("kill @e[nbt={Item:{tag:{is_itm:1}}}]")

    #item outside of being held 
    main_page.append("\n\n#global item code\n\n")
 
    return main_page