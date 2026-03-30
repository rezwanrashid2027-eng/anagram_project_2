import load_dictionary

word_list = load_dictionary.load('2of4brif.txt')


anagrams = []

user_word = input("Enter a word to see the anagrams: ").lower()
user_word = sorted(user_word)

for word in word_list:

    if sorted(word) == sorted(user_word) and user_word != word:

        anagrams.append(word)


print(f"\nCount of anagrams: {len(anagrams)}\n", *anagrams, sep="\n")