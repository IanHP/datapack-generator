


def create_model(data, pages):

    item_data = data["item_list"]

    #get count of each item
    item_dic = {}
    for item in item_data:
        if len(item["custom_texture"]) > 0:
            
            item_type = item["item_type"]
            if item_type in item_dic:
                item_dic[item_type][0] = item_dic[item_type][0] + 1
            else:
                item_dic[item_type] = [1,1]

                #creates initial page
                page = []
                page.append('{')
                page.append('\t"parent": "item/generated",')
                page.append('\t"textures": {')
                page.append('\t\t"layer0": "item/' + item_type + '"')
                page.append('\t},')
                page.append('\t"overrides": [')
                page.append('\t]')
                page.append('}')

                page_dir = "assets\\minecraft\\models\\item\\" + item_type + ".json"
                pages[page_dir] = page
            
    
    #create files for each one 
    for item in item_data:
        if len(item["custom_texture"]) > 0:
            
            item_type = item["item_type"]

            #add to orginal file
            page_dir = "assets\\minecraft\\models\\item\\" + item_type + ".json"
            num = item_dic[item_type][1]
            custom_model = '\t\t{"predicate": {"custom_model_data":' + str(num) + '}, "model": "item/' + item_type + str(num) + '"}'

            if item_dic[item_type][1] != 1:
                custom_model = custom_model + ','

            pages[page_dir].insert(6, custom_model)
            item_dic[item_type][1] = item_dic[item_type][1] + 1

            #create new file
            page = []
            page.append('{')
            page.append('\t"parent": "item/generated",')
            page.append('\t"textures": {')
            page.append('\t\t"layer0": "item/' + item_type + str(num) + '"')
            page.append('\t}')
            page.append('}')

            page_dir = "assets\\minecraft\\models\\item\\" + item_type + str(num) + ".json"
            pages[page_dir] = page

            item["custom_texture_num"] = str(num)
     
    return data, pages
