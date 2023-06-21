


def insert_item(item_data, num):
    """Takes item data and creates data necessary for /give or /item
    """

    item_type = item_data["item_type"]
    item_name = item_data["item_name"]
    name_color = item_data["name_color"]
    item_lore = lore_splitter(item_data["item_lore"])
    display = 'display:{Name:\'{"text":"' + item_name + '","color":"' + name_color + '","italic":true}\', Lore:[\'{"text":"' + item_lore + '","color":"gray","italic":true}\']}'

    if len(item_data["custom_texture"]) > 0:
        item_custom_num = item_data["custom_texture_num"]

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
    item_lore = lore_splitter(item_data["item_lore"])
    display = 'display:{Name:\'{"text":"' + item_name + '","color":"' + name_color + '","italic":true}\', Lore:[\'{"text":"' + item_lore + '","color":"gray","italic":true}\']}'

    if len(item_data["custom_texture"]) > 0:
        item_custom_num = item_data["custom_texture_num"]

        item = "{Item:{id:\"minecraft:" + item_type + "\",tag:{is_itm:1, itm:" + str(num) + ", CustomModelData:" + item_custom_num + ", " + display + "}}}"
    else:
        item = "{Item:{id:\"minecraft:" + item_type + "\",tag:{is_itm:1, itm:" + str(num) + ", " + display + "}}}"

    return item


def lore_splitter(lore):
    lore_num = 0 #the current length of the line being created. Once that line is greater then line length, it will be added
    final_lore = "" #the complete [entered] lore
    end_index = 0 #the first word of the line being read.
    line_length = 20 #max possible line length
    
    lore = lore.replace("\n", "")
    split_lore = lore.split(" ")

    #goes through each word
    for start_index, word in enumerate(split_lore):
        lore_num = lore_num + len(word)

        #if the line being read becomes larger then the line length, it is added (including the word that pushed it over)
        if lore_num > line_length:
            
            #adds in each word
            for word2 in split_lore[end_index:start_index+1]:
                final_lore = final_lore + word2 + " "
            final_lore = final_lore + '"}\',\'{"text":"'
            
            end_index = start_index + 1
            lore_num = 0
    
    
    #adds in remaining words
    if lore_num > 0:
        for word2 in split_lore[end_index:]:
            final_lore = final_lore + word2 + " "
    
    return final_lore
  


if __name__ == "__main__":

    lore = "We should get together so we can do like the final part of planning this stuff together You dont need to play Hl1 tbh, by todays standards it is a bit rough around the edges. Getting a summery of what happened would help tho"
    test = lore_splitter(lore)
    print(test)