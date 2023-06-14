


def main(num, main_page):
    """Adds the states code to main
    """

    main_page.append("\n")

    main_page.append("#states during")
    
    for st_index in range(1, num+1):
        main_page.append(f"execute if score State Main matches {st_index} run function main:st_dur/{st_index}")


    return main_page