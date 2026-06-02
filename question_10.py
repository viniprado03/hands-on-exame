def is_palindrome(text):
    cleaned_text = text.lower().replace(" ", "")
    return cleaned_text == cleaned_text[::-1]

if __name__ == "__main__":
    test_string = ["nurses run", "brf consulting", "egg", "level up", "madam"]

    for word in test_string:
        result = is_palindrome(word)
        print(f"{word} is a palindrome: {result}")

