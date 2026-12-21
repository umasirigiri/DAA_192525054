def is_palindrome(word):
    left, right = 0, len(word) - 1
    while left < right:
        if word[left] != word[right]:
            return False
        left += 1
        right -= 1
    return True

def first_palindrome(words):
    for word in words:
        if is_palindrome(word):
            return word
    return ""

words = ["abc", "car", "ada", "racecar", "cool"]
print(first_palindrome(words))