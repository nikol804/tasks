def count_words(string):
    word_count = {}
    words = string.split()

    for word in words:
        word = word.lower()
        word = word.strip('.,!?-')

        if word:
            if word in word_count:
                word_count[word] = word_count[word] + 1
            else:
                word_count[word] = 1

    return word_count

print(count_words("A man, a plan, a canal -- Panama"))
print(count_words("Doo bee doo bee doo"))
