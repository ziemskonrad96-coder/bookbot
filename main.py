from stats import get_num_words, get_chars_dict

def main():
    text=get_book_text("books/frankenstein.txt")
    num_words=get_num_words(text)
    character_count=get_chars_dict(text)
    print(f"Found {num_words} total words")
    print(character_count)
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()
main()
