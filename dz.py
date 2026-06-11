def max_number(text):
    numbers = text.split()
    numbers = [int(n) for n in numbers]
    max_num = numbers[0]
    for n in numbers:
        if n > max_num:
            max_num = n
    return max_num


a1 = max_number("3 10 7 25 1")
print(a1)


def is_palindrome(text):
    return text == text[::-1]


print(is_palindrome("level"))
print(is_palindrome("hello"))


def is_anagram(word, word2):
    return sorted(word) == sorted(word2) and word != word2


print(is_anagram("listen", "silent"))
print(is_anagram("evil", "vile"))
print(is_anagram("hello", "world"))
print(is_anagram("racecar", "racecra"))


def compress_numbers(numbers):
    if not numbers:
        return []
    result = []
    current_number = numbers[0]
    count = 1
    for num in numbers[1:]:
        if num == current_number:
            count += 1
        else:
            result.append([current_number, count])
            current_number = num
            count = 1
    result.append([current_number, count])
    return result
print(compress_numbers([1, 1, 1, 2, 2, 3]))


def group_by_length(words):
    result = {}
    for word in words:
        length = len(word)
        if length not in result:
            result[length] = []
        result[length].append(word)
    for length in result:
        result[length].sort()
    return result
print(group_by_length(["cat", "dog", "python", "java", "go"]))
