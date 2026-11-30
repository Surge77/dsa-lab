import random
import unittest

import pytest

from Non_Linear.heaps.min_heap import MinHeap  # Adjust import path as needed for your project


class TestMinHeap(unittest.TestCase):

    def setUp(self):
        self.heap = MinHeap()

    def test_empty_heap(self):
        self.assertEqual(len(self.heap), 0)
        with self.assertRaises(IndexError):
            self.heap.get_min()
        with self.assertRaises(IndexError):
            self.heap.extract_min()

    def test_single_element(self):
        self.heap.insert(10)
        self.assertEqual(self.heap.get_min(), 10)
        self.assertEqual(len(self.heap), 1)
        self.assertEqual(self.heap.extract_min(), 10)
        self.assertEqual(len(self.heap), 0)
        with self.assertRaises(IndexError):
            self.heap.get_min()

    def test_multiple_insert_extract(self):
        elements = [5, 3, 8, 1, 7]
        for el in elements:
            self.heap.insert(el)
        result = [self.heap.extract_min() for _ in range(len(elements))]
        self.assertEqual(result, sorted(elements))

    def test_duplicates(self):
        elements = [2, 2, 1, 1, 3]
        for el in elements:
            self.heap.insert(el)
        result = [self.heap.extract_min() for _ in range(len(elements))]
        self.assertEqual(result, sorted(elements))

    def test_negative_numbers(self):
        elements = [0, -10, -3, 5, -1]
        for el in elements:
            self.heap.insert(el)
        result = [self.heap.extract_min() for _ in range(len(elements))]
        self.assertEqual(result, sorted(elements))

    def test_heap_property_after_insert(self):
        # After each insert, get_min should always be the smallest
        elements = [7, 3, 5, 1, 9]
        expected_mins = []
        for el in elements:
            self.heap.insert(el)
            expected_mins.append(min(elements[:elements.index(el)+1]))
        actual_mins = []
        heap2 = MinHeap()
        for i, el in enumerate(elements):
            heap2.insert(el)
            actual_mins.append(heap2.get_min())
        self.assertEqual(actual_mins, [7, 3, 3, 1, 1])

if __name__ == '__main__':
    unittest.main()


def test_heapify_builds_a_valid_heap_in_place_of_the_contents():
    rng = random.Random(3)
    for _ in range(50):
        values = [rng.randint(-20, 20) for _ in range(rng.randint(0, 40))]
        heap = MinHeap()
        heap.insert(999)
        heap.heapify(values)
        data = heap.data
        assert all(data[(i - 1) // 2] <= data[i] for i in range(1, len(data)))
        assert [heap.extract_min() for _ in range(len(values))] == sorted(values)


def test_replace_pops_the_minimum_then_pushes():
    heap = MinHeap()
    heap.heapify([5, 1, 3])
    assert heap.replace(4) == 1
    assert [heap.extract_min() for _ in range(3)] == [3, 4, 5]
    with pytest.raises(IndexError):
        heap.replace(1)
