from stats import get_book_text, count_chars, sort_list
import sys

def main():
    args = sys.argv
    if len(args) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        path = args[1]
        text = get_book_text(path)
        count = len(text.split())
        chars = count_chars(text)
        # print(chars)
        # print(sort_list(chars))
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        print(f"Found {count} total words")
        print("--------- Character Count -------")
        for i in sort_list(chars):
            print(f'{i["char"]}: {i["num"]}')
main()
