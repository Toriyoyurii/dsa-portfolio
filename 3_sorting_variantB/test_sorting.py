# test_sorting.py
# Unit və edge case testləri. Hazır sorted() ilə müqayisə etmirik, gözlənilən nəticələr əl ilə yazılıb.

import random
import unittest

from sorting_algorithms import insertion_sort, merge_sort, quick_sort

KEY = lambda p: p[1]

ALGOS = {
    "insertion":     lambda a: insertion_sort(a, KEY),
    "merge":         lambda a: merge_sort(a, KEY),
    "quick_first":   lambda a: quick_sort(a, KEY, "first"),
    "quick_median3": lambda a: quick_sort(a, KEY, "median3"),
}


def make(*prices):
    """Qiymətlərdən (ad, qiymət, reytinq_sirasi) siyahısı düzəldir. Reytinq = ilkin sıra."""
    return [(f"P{i}", v, i + 1) for i, v in enumerate(prices)]


def prices(lst):
    return [p[1] for p in lst]


def ranks(lst):
    return [p[2] for p in lst]


def is_sorted(lst):
    return all(lst[i][1] <= lst[i + 1][1] for i in range(len(lst) - 1))


class TestSorting(unittest.TestCase):

    def test_1_empty(self):
        """Boş siyahı"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(f([]), [])

    def test_2_single(self):
        """Tək element"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(f(make(7)), make(7))

    def test_3_duplicates(self):
        """Təkrarlanan açarlar"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(prices(f(make(5, 3, 5, 3, 5))), [3, 3, 5, 5, 5])

    def test_4_negative_and_zero(self):
        """Mənfi və sıfır qiymətlər"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(prices(f(make(0, -5, 10, -5, 0))), [-5, -5, 0, 0, 10])

    def test_5_already_sorted(self):
        """Artıq sıralanmış massiv"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(prices(f(make(1, 2, 3, 4, 5))), [1, 2, 3, 4, 5])

    def test_6_reverse_sorted(self):
        """Tərs sıralanmış massiv"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                self.assertEqual(prices(f(make(5, 4, 3, 2, 1))), [1, 2, 3, 4, 5])

    def test_7_stability_insertion_merge(self):
        """Insertion və Merge stabildir: eyni qiymətlilərin reytinq sırası saxlanılır"""
        data = make(50, 20, 50, 10, 20, 50)
        for name in ("insertion", "merge"):
            with self.subTest(alg=name):
                self.assertEqual(ranks(ALGOS[name](data)), [4, 2, 5, 1, 3, 6])

    def test_8_quick_is_not_stable(self):
        """Quick Sort stabil deyil: bu nümunədə bərabər qiymətlilərin sırası pozulur"""
        data = make(50, 50, 50, 10)                       # reytinqlər: 1, 2, 3, 4
        result = ranks(ALGOS["quick_first"](data))
        self.assertEqual(result, [4, 1, 3, 2])            # 2 və 3 yer dəyişib
        self.assertNotEqual(result, [4, 1, 2, 3])         # stabil olsaydı belə olardı

    def test_9_input_not_modified(self):
        """Orijinal siyahı dəyişmir"""
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                data = make(3, 1, 2)
                f(data)
                self.assertEqual(prices(data), [3, 1, 2])

    def test_10_random_large(self):
        """Təsadüfi 500 elementli massiv: sıralıdır və elementlər itməyib"""
        rnd = random.Random(1)
        data = [(f"P{i}", rnd.randint(-100, 100), i + 1) for i in range(500)]
        for name, f in ALGOS.items():
            with self.subTest(alg=name):
                res = f(data)
                self.assertEqual(len(res), 500)
                self.assertTrue(is_sorted(res))
                self.assertEqual(sum(prices(res)), sum(prices(data)))


if __name__ == "__main__":
    unittest.main(verbosity=2)