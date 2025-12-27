def is_palindrome(text):
    if text is None:
        return False
    text = str(text)
    clean = ''.join(c.lower() for c in text if c.isalnum())
    return clean == clean[::-1]


if __name__ == "__main__":
    test1 = is_palindrome("A man, a plan, a canal -- Panama")
    test2 = is_palindrome("Madam, I'm Adam!")
    test3 = is_palindrome(333)
    test4 = is_palindrome(None)
    test5 = is_palindrome("Abracadabra")

    print("Test 1:", test1)
    print("Test 2:", test2)
    print("Test 3:", test3)
    print("Test 4:", test4)
    print("Test 5:", test5)
