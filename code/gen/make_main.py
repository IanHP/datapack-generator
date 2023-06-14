


def make_main(data, pages):
    """Creates a list of strings that will become main.mcfunction
    """
    ind = "data\\main\\functions\\main.mcfunction"
    pages[ind] = []

    pages[ind].append("#join code\nscoreboard players add @a Join 0\nexecute as @a[scores={Join=0}] run function main:join\nscoreboard players reset * Join\nscoreboard players set @a Join 1")

    return pages