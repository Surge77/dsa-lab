"""Tests for the dynamic array (Linear/arrays.py). The drill grades `my_array` with this file."""

import pytest

from Linear.arrays import MyArray


def filled(*values):
    array = MyArray()
    for value in values:
        array.append(value)
    return array


def test_append_get_len():
    array = filled(10, 20, 30)
    assert len(array) == 3
    assert [array.get(i) for i in range(3)] == [10, 20, 30]
    assert array[1] == 20
    assert list(array) == [10, 20, 30]


def test_get_and_set_bounds():
    array = filled(1, 2)
    with pytest.raises(IndexError):
        array.get(2)
    with pytest.raises(IndexError):
        array.get(-1)
    array.set(1, 9)
    assert list(array) == [1, 9]
    with pytest.raises(IndexError):
        array.set(2, 0)


def test_growth_doubles_and_amortises():
    array = MyArray()
    for i in range(1000):
        array.append(i)
    assert list(array) == list(range(1000))
    assert array.capacity >= 1000
    # Doubling from 4 reaches >= 1000 after 8 resizes; growing by a constant would need hundreds.
    assert array.resize_count <= 10


def test_insert_shifts_right():
    array = filled(1, 2, 4)
    array.insert(2, 3)
    array.insert(0, 0)
    array.insert(len(array), 5)
    assert list(array) == [0, 1, 2, 3, 4, 5]
    with pytest.raises(IndexError):
        array.insert(7, 0)
    with pytest.raises(IndexError):
        array.insert(-1, 0)


def test_insert_into_full_buffer_resizes():
    array = filled(1, 2, 3, 4)
    assert len(array) == array.capacity
    array.insert(0, 0)
    assert list(array) == [0, 1, 2, 3, 4]


def test_delete_shifts_left():
    array = filled(10, 20, 30, 40)
    array.delete(1)
    assert list(array) == [10, 30, 40]
    array.delete(0)
    array.delete(len(array) - 1)
    assert list(array) == [30]
    with pytest.raises(IndexError):
        array.delete(5)


def test_pop():
    array = filled(1, 2, 3)
    assert array.pop() == 3
    assert list(array) == [1, 2]
    array.pop()
    array.pop()
    with pytest.raises(IndexError):
        array.pop()


def test_search_and_membership():
    array = filled("a", "b", "c")
    assert array.contains("b") and "c" in array
    assert "z" not in array
    assert array.index_of("c") == 2
    assert array.index_of("z") == -1


def test_clear():
    array = filled(1, 2, 3)
    array.clear()
    assert len(array) == 0
    assert list(array) == []
    array.append(7)
    assert list(array) == [7]


def test_str_shows_only_live_elements():
    assert str(filled(1, 2)) == "[1, 2]"
