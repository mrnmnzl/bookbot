def get_num_words(content):
  content_as_array = content.split()
  return len(content_as_array)
  
def get_character_counts(content):
  character_counts = {}
  for char in content:
    lower_char = char.lower()
    if lower_char in character_counts:
      character_counts[lower_char] += 1
    else:
      character_counts[lower_char] = 1
    
  return character_counts

def sort_on(items):
    return items["num"]

def sort_character_dict(char_dict):
  char_list = []
  for char_entry in char_dict:
    count = char_dict[char_entry]
    if char_entry.isalpha():
      char_list.append({"char": char_entry, "num": count})
    
  char_list.sort(reverse=True, key=sort_on)
  
  return char_list
  