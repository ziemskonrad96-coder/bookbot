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
