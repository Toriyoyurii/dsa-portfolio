# sorting_algorithms.py
# Variant B: E-ticarət platformasında məhsul çeşidləmə mühərriki
# Məhsul formatı: (ad, qiymət, reytinq_sirasi). Çeşidləmə açarı: qiymət (p[1]).
# Hazır sort(), sorted(), heapq istifadə olunmur, hamısı əl ilə yazılıb.

import sys

# "first" pivot + artıq sıralı giriş çox dərin rekursiya yaradır.
# Python-un defolt limiti (~1000) bunun üçün azdır.
sys.setrecursionlimit(50000)


def insertion_sort(arr, key=lambda x: x):
    """Insertion Sort. Stabil. Ən yaxşı O(n), orta/ən pis O(n^2). Əlavə yaddaş O(1)."""
    a = arr[:]                       # orijinalı dəyişməmək üçün surət
    for i in range(1, len(a)):
        cur = a[i]                   # sol hissədə yerinə qoyulacaq element
        j = i - 1
        # Yalnız STRICT böyük olanları sağa sürüşdürürük.
        # ">=" yazsaydıq, bərabər elementlərin sırası pozulardı (stabil olmazdı).
        while j >= 0 and key(a[j]) > key(cur):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return a


def merge_sort(arr, key=lambda x: x):
    """Merge Sort. Stabil. Həmişə Θ(n log n). Əlavə yaddaş O(n)."""
    if len(arr) <= 1:                # baza halı
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], key)     # sol yarını sırala
    right = merge_sort(arr[mid:], key)    # sağ yarını sırala
    return _merge(left, right, key)       # birləşdir


def _merge(left, right, key):
    """İki sıralı siyahını bir sıralı siyahıya birləşdirir."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # "<=" vacibdir: açarlar bərabərdirsə SOLDAKI götürülür -> stabillik saxlanılır.
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])          # qalan elementləri əlavə et
    result.extend(right[j:])
    return result


def _choose_pivot(a, lo, hi, key, pivot):
    """Pivotun indeksini qaytarır.
    'first'   : ilk element
    'median3' : ilk, orta və son elementin medianı"""
    if pivot == "first":
        return lo
    mid = (lo + hi) // 2
    x, y, z = key(a[lo]), key(a[mid]), key(a[hi])
    if (x <= y <= z) or (z <= y <= x):
        return mid
    if (y <= x <= z) or (z <= x <= y):
        return lo
    return hi


def _quick(a, lo, hi, key, pivot):
    """a[lo..hi] hissəsini yerində (in-place) sıralayır."""
    if lo >= hi:                     # baza halı: 0 və ya 1 element
        return
    p = _choose_pivot(a, lo, hi, key, pivot)
    a[lo], a[p] = a[p], a[lo]        # pivotu başa qoyuruq
    pv = key(a[lo])
    i = lo
    # partition: pivotdan KİÇİK olanları sola yığırıq
    for j in range(lo + 1, hi + 1):
        if key(a[j]) < pv:
            i += 1
            a[i], a[j] = a[j], a[i]  # uzaq məsafəli yer dəyişməsi stabilliyi pozur
    a[lo], a[i] = a[i], a[lo]        # pivot son yerinə düşür
    _quick(a, lo, i - 1, key, pivot)
    _quick(a, i + 1, hi, key, pivot)


def quick_sort(arr, key=lambda x: x, pivot="median3"):
    """Quick Sort. STABİL DEYİL. Orta Θ(n log n), ən pis O(n^2). Rekursiya yaddaşı O(log n)."""
    a = arr[:]
    _quick(a, 0, len(a) - 1, key, pivot)
    return a


if __name__ == "__main__":
    by_price = lambda p: p[1]
    products = [("A", 50, 1), ("B", 20, 2), ("C", 50, 3), ("D", 10, 4)]
    print("Insertion:", [p[0] for p in insertion_sort(products, by_price)])   # D B A C
    print("Merge    :", [p[0] for p in merge_sort(products, by_price)])       # D B A C

    items = [("A", 50, 1), ("B", 50, 2), ("C", 50, 3), ("D", 10, 4)]
    print("Quick    :", [p[0] for p in quick_sort(items, by_price, "first")])  # D A C B (stabil deyil)