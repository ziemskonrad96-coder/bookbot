def main():
        text=get_book_text("books/frankenstein.txt")
        num_words=get_num_words(text)
        print(f"Found {num_words} total words")
def get_book_text(path_to_file):
	with open(path_to_file) as f:
		return f.read()

def get_num_words(text):
	words=len(text.split())
	return words
main()
