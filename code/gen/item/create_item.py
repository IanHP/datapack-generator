


def insert_item(item_data, num):
    """Takes item data and creates data necessary for /give or /item
    """

    item_type = item_data["item_type"]
    item_name = item_data["item_name"]
    name_color = item_data["name_color"]
    item_lore = item_data["item_lore"]

    if len(item_data["custom_texture"]) > 0:
        item_custom_num = item_data["custom_texture_num"]

        display = 'display:{Name:\'{"text":"' + item_name + '","color":"' + name_color + '"}\', Lore:[\'{"text":"' + item_lore + '"}\']}'
        item = item_type + "{is_itm:1, itm:" + str(num) + ", CustomModelData:" + item_custom_num + ", " + display + "} 1"
    else:
        item = item_type + "{is_itm:1, itm:" + str(num) + ", " + display + "} 1"

    return item



def summon_item(item_data, num):
    """Takes item data and creates data necessary for /summon
    """

    item_type = item_data["item_type"]
    item_name = item_data["item_name"]
    name_color = item_data["name_color"]
    item_lore = item_data["item_lore"]

    if len(item_data["custom_texture"]) > 0:
        item_custom_num = item_data["custom_texture_num"]

        display = 'display:{Name:\'{"text":"' + item_name + '","color":"' + name_color + '"}\', Lore:[\'{"text":"' + item_lore + '"}\']}'
        item = "{Item:{id:\"minecraft:" + item_type + "\",tag:{is_itm:1, itm:" + str(num) + ", CustomModelData:" + item_custom_num + ", " + display + "}}}"
    else:
        item = "{Item:{id:\"minecraft:" + item_type + "\",tag:{is_itm:1, itm:" + str(num) + ", " + display + "}}}"

    return item