import sys
from stats import get_num_words, get_character_counts, sort_character_dict

def get_book_text(path_to_file):
    with open(path_to_file) as f:
      file_contents = f.read()
      return file_contents

def main():
  if len(sys.argv) < 2: 
    print("Usage: python3 main.py <path_to_book>") 
    sys.exit(1) 
    
  file_path = sys.argv[1]
  content = get_book_text(file_path)
  count = get_num_words(content)
  characters = get_character_counts(content)
  sorted_characters = sort_character_dict(characters)
  
  print("============ BOOKBOT ============")
  print("Analyzing book found at " + file_path)
  print("----------- Word Count ----------")
  print("Found " + str(count) + " total words")
  print("--------- Character Count -------")
  for i in sorted_characters:
    print(i["char"] + ": " + str(i["num"]))
    
  print("============= END ===============")
  
  
main()