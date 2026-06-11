def check_name(name):
    if any(char.isdigit() for char in name) or not name.replace(" ", "").isalpha():
        return False
    else:
        return True

def division(a: int | float, b: int | float):
    if type(a) not in (int, float) or type(b) not in (int, float):
        raise ValueError("Можно использовать только числа!")
    if b == 0:
        raise ZeroDivisionError("Нельзя делить на ноль!")
    return a / b

def analyze_text(text:str):
    text = text.lower()
    vowels = "аеёиоуыэюя"
    consonants = "бвгджзйклмнпрстфхцчшщ"
    vowel = 0
    consonant = 0
    space = text.count(" ")
    for char in text:
        if char in vowels:
            vowel += 1
        elif char in consonants:
            consonant += 1
    return f"гласные: {vowel}, согласные: {consonant}, пробелы: {space}"

f3 = analyze_text("скоро будет время")
print(f3)