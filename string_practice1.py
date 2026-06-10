ask_sentence = input("Please enter a sentence: ").strip()
no_spaces = ask_sentence.replace(" ", "")
print(f"The sentence you entered has {len(ask_sentence.split())} words and {len(no_spaces)} characters (excluding    spaces).")