import sys
from stats import get_num_words, get_chars_dict, listbuilder
if len(sys.argv)!=2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
def main():
    text=get_book_text(sys.argv[1])
    num_words=get_num_words(text)
    character_count=get_chars_dict(text)
    sorted_chars=listbuilder(character_count)
    print(f"Found {num_words} total words")
    
    for item in sorted_chars:
        c=item["char"]
        n=item["num"]
        if c.isalpha():
            print(f"{c}: {n}")
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()
main()
