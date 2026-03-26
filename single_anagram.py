import load_dictionary

word_list = load_dictionary.load('../anagram_project/2of4brif.txt')

anagram = []

user_word = input("Enter a word to find anagrams: ").lower()
user_sort = sorted(user_word)

for word in word_list:
    if sorted(word) == sorted(user_word) and user_word != word:
        anagram.append(word)

print(f"Count of anagrams: {len(anagram)}\n", *anagram, sep='\n')