from main import *

def test_perimeter_of_faces():
    assert perimeter_of_faces(1,2,3) == 24
    assert perimeter_of_faces(0,0,0.6) != 2, "wrong result"


def test_avg_perimeter():
    assert avg_perimeter(6) == 1
    assert avg_perimeter(12) == 2


def test_area_of_sides():
    assert area_of_sides(1,2,3) == 22
    assert area_of_sides(2,3,4) == 52


def test_volume():
    assert volume(1, 2, 3) == 6
    assert volume(2, 3, 4) == 24


def test_avg_area():
    assert avg_area(6) == 1
    assert avg_area(12) == 2


def test_count_long_words():
    assert count_long_words("realistic") == 1
    assert count_long_words("hyperrealistic futuristic world") == 2

if __name__ == '__main__':
    test_perimeter_of_faces()
    test_area_of_sides()
    test_volume()
    test_avg_perimeter()
    test_avg_area()
    test_count_long_words()
