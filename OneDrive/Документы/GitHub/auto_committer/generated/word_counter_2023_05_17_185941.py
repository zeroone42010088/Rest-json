text = input("Text: ")
words = text.split()
print("Words:", len(words), "Unique:", len(set(words)))
