def perimeter_of_faces(a, b, c):
    perimeter = 4 * a + 4 * b + 4 * c
    return perimeter


def avg_perimeter(per):
    return per / 6


def area_of_sides(a, b, c):
    area = 2 * (a * b + b * c + c * a)
    return area


def avg_area(a):
    return a / 6


def volume(a, b, c):
    volume = a * b * c
    return volume

def count_long_words(text):
    words = text.split()
    count = 0
    for word in words:
        if len(word) > 5:
            count += 1
    return count
# result=count_long_words("Chargo ggagogg manchauggauggagoggchaubunagungamaugg")
# print(result)


