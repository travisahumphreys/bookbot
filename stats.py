def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def count_chars(text):
    deduplicate = text.lower()
    char_map = {}
    for c in deduplicate:
        if (c in char_map) == False:
            char_map[c] = 1
        else:
            char_map[c] += 1
    return char_map

def sort_on(items):
    return items["num"]

def sort_list(char_map):
    report_list = []
    expand_dict = {}
    for key in char_map:
        expand_dict = {}
        if key.isalpha():
            expand_dict["char"] = key
            expand_dict["num"] = char_map[key]
            report_list.append(expand_dict)
    report_list.sort(reverse=True, key=sort_on)
    return report_list

