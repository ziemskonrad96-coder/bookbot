def get_num_words(text):
    words=len(text.split())
    return words
def get_chars_dict(text):
    characters={}
    string=text.lower()
    for character in string:
        if character not in characters:
            characters[character]=1
        else:
            characters[character] +=1
    return characters
def sort_on(dict_list):
    return dict_list["num"]
def listbuilder(characters):
    dict_list=[]
    for character, num in characters.items():
        split_dict={}
        split_dict["char"] = character
        split_dict["num"] = num
        dict_list.append(split_dict)
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list
