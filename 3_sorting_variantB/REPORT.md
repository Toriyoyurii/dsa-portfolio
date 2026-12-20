# Mini-Case: Variant B. E-Ticarət Platformasında Məhsul Çeşidləmə Mühərriki

**Tələbə:** Quliyeva Fatimə | **Fənn:** VSA1 | **Dil:** Python 3.14
**Seçilmiş variant:** Variant B

## 1. Problem Analizi və Struktur Seçimi

Onlayn mağazada N məhsul (ad, qiymət, reytinq sırası) qiymətə görə çeşidlənməlidir. Eyni qiymətli
məhsulların əvvəlki reytinq sırası pozulmamalıdır (stabillik tələbi). Üç alqoritm müqayisə edilir:

| Alqoritm | Üstünlüyü | Çatışmazlığı | Time-space trade-off |
|---|---|---|---|
| Insertion Sort | Sadədir, stabildir, demək olar sıralı verilənlərdə çox sürətlidir O(n) | Böyük N-də yavaşdır O(n²) | Əlavə yaddaş O(1) (in-place), amma zaman baha |
| Merge Sort | Həmişə O(n log n), stabildir | Əlavə O(n) yaddaş lazımdır | Yaddaş qurban verilir, zaman və stabillik qazanılır |
| Quick Sort | Praktikada sürətli, əlavə yaddaş az (O(log n) rekursiya) | Stabil deyil, pis pivotda O(n²) | Az yaddaş və yüksək sürət, amma stabillik itirilir |

**Nəticə:** Məsələdə stabillik məcburi tələbdir. Quick Sort stabil olmadığı üçün uyğun deyil.
Insertion Sort stabildir, amma böyük N-də çox yavaşdır (N=10000 təsadüfi girişdə 2072 ms).
Merge Sort həm stabildir, həm də həmişə O(n log n) işləyir, ona görə bu məsələ üçün ən uyğun
alqoritm **Merge Sort**-dur. Qarşılığında O(n) əlavə yaddaş ödənilir.

## 2. Mənbə Kodu və Sənədləşdirmə

Kod `sorting_algorithms.py` faylındadır. Hazır `sort()`, `sorted()`, `heapq` istifadə olunmayıb,
alqoritmlər əl ilə yazılıb. Kod modulyardır: `insertion_sort`, `merge_sort` (+ köməkçi `_merge`),
`quick_sort` (+ köməkçi `_quick`, `_choose_pivot`). Hər funksiyada docstring və şərhlər var.

- **Insertion Sort:** stabillik `>` işarəsi ilə təmin olunur (yalnız strikt böyük elementlər sürüşdürülür).
- **Merge Sort:** stabillik `_merge` funksiyasında `<=` işarəsi ilə təmin olunur (bərabər olduqda soldakı götürülür).
- **Quick Sort:** partition zamanı uzaq məsafəli elementlərin yer dəyişməsi bərabər açarların sırasını poza bilər.
  İki pivot strategiyası reallaşdırılıb: `first` (ilk element) və `median3` (ilk, orta, son elementin medianı).

Digər fayllar: `test_sorting.py` (testlər), `benchmark.py` (ölçmə və qrafik), `results/` (nəticələr).

## 3. Test Halları

Testlər `test_sorting.py` faylındadır (`python test_sorting.py`). Cəmi 10 test var, hər biri
alqoritmlərin hamısı (Insertion, Merge, Quick-first, Quick-median3) üçün işlədilir.

| № | Ssenari | Gözlənilən nəticə | Nəticə |
|---|---|---|---|
| 1 | Boş siyahı | Boş siyahı qaytarılır | Keçdi |
| 2 | Tək element | Eyni element qaytarılır | Keçdi |
| 3 | Təkrarlanan açarlar | [3, 3, 5, 5, 5] | Keçdi |
| 4 | Mənfi və sıfır qiymətlər | [-5, -5, 0, 0, 10] | Keçdi |
| 5 | Artıq sıralanmış massiv | Dəyişmir | Keçdi |
| 6 | Tərs sıralanmış massiv | Düzgün sıralanır | Keçdi |
| 7 | Insertion və Merge stabilliyi | Reytinq sırası: [4, 2, 5, 1, 3, 6] | Keçdi |
| 8 | Quick Sort-un stabil olmaması | Reytinq sırası [4, 1, 3, 2] (2 və 3 yer dəyişir) | Keçdi |
| 9 | Orijinal siyahı dəyişmir | Giriş siyahısı toxunulmaz qalır | Keçdi |
| 10 | Təsadüfi 500 element | Sıralıdır, elementlər itməyib | Keçdi |

## 4. Nəzəri və Empirik Performans Analizi

### 4.1 Nəzəri mürəkkəblik

| Alqoritm | Ən yaxşı (Ω) | Orta (Θ) | Ən pis (O) | Əlavə yaddaş | Stabil |
|---|---|---|---|---|---|
| Insertion | Ω(n) | Θ(n²) | O(n²) | O(1) | Bəli |
| Merge | Ω(n log n) | Θ(n log n) | O(n log n) | O(n) | Bəli |
| Quick (first pivot) | Ω(n log n) | Θ(n log n) | O(n²) (sıralı giriş) | O(log n), ən pis halda O(n) | Xeyr |
| Quick (median3) | Ω(n log n) | Θ(n log n) | O(n²) | O(log n), ən pis halda O(n) | Xeyr |

### 4.2 Empirik ölçmə

Ölçmə `benchmark.py` ilə, `time.perf_counter()` istifadə edilərək eyni kompüterdə aparılıb.
Hər ölçmə 3 dəfə təkrarlanıb və ən kiçik vaxt götürülüb. N = 1000, 2000, 5000, 10000.
Giriş növləri: təsadüfi (seed=42), artan və azalan (hər üçündə təkrarlanan qiymətlər var ki,
stabillik yoxlana bilsin). "Stabil?" sütunu həmin verilən üçün bütün N-lərdə reytinq sırasının
saxlanılıb-saxlanılmadığını göstərir.

### random giriş (vaxt, ms)

| Alqoritm | N=1000 | N=2000 | N=5000 | N=10000 | Stabil? |
|---|---|---|---|---|---|
| Insertion | 19.31 | 78.36 | 573.05 | 2071.99 | Bəli |
| Merge | 1.35 | 2.95 | 10.76 | 18.20 | Bəli |
| Quick_first | 0.75 | 1.81 | 7.08 | 11.79 | Xeyr |
| Quick_median3 | 0.78 | 1.81 | 10.11 | 11.91 | Xeyr |

### ascending giriş (vaxt, ms)

| Alqoritm | N=1000 | N=2000 | N=5000 | N=10000 | Stabil? |
|---|---|---|---|---|---|
| Insertion | 0.09 | 0.19 | 0.49 | 1.13 | Bəli |
| Merge | 0.90 | 2.01 | 5.18 | 11.53 | Bəli |
| Quick_first | 20.28 | 76.82 | 468.69 | 1787.58 | Bəli* |
| Quick_median3 | 0.60 | 1.31 | 3.66 | 8.50 | Xeyr |

### descending giriş (vaxt, ms)

| Alqoritm | N=1000 | N=2000 | N=5000 | N=10000 | Stabil? |
|---|---|---|---|---|---|
| Insertion | 39.59 | 159.57 | 1013.46 | 4069.67 | Bəli |
| Merge | 0.94 | 2.16 | 5.59 | 12.32 | Bəli |
| Quick_first | 18.92 | 73.62 | 429.49 | 1676.68 | Xeyr |
| Quick_median3 | 4.80 | 18.29 | 100.43 | 400.33 | Xeyr |

*Quick_first artan girişdə "Bəli" göstərir, amma bu təsadüfidir: pivot (ilk element) ən kiçik
olduğu üçün heç bir yer dəyişməsi baş vermir və massiv olduğu kimi qalır. Bu, Quick Sort-un
ümumilikdə stabil olması demək deyil. Təsadüfi və azalan girişdə, eləcə də median3 ilə artan girişdə
stabillik pozulur.

![Qrafik](results/benchmark.png)

### 4.3 Müşahidələr

- **Təsadüfi giriş:** Insertion Sort N 10 dəfə artanda (1000-dən 10000-ə) 19.31 ms-dən 2071.99 ms-ə
  qalxır, yəni təxminən 107 dəfə. Bu, O(n²) artımına uyğundur. Merge Sort eyni aralıqda 1.35 ms-dən
  18.20 ms-ə (təxminən 13 dəfə) qalxır, bu da n log n artımına uyğundur. Quick Sort ən sürətlidir
  (N=10000-də təxminən 11.8 ms). N=5000-də `first` və `median3` arasındakı fərq (7.08 və 10.11 ms)
  ölçmə küyü ola bilər, çünki N=10000-də ikisi demək olar bərabərdir.
- **Artan giriş:** Insertion Sort ən yaxşı halındadır: N=10000-də cəmi 1.13 ms, artım demək olar
  xəttidir O(n). Quick_first ən pis halına düşür: 20.28 ms-dən 1787.58 ms-ə (təxminən 88 dəfə),
  yəni kvadratik artım. Median3 bu problemi həll edir (N=10000-də 8.50 ms).
- **Azalan giriş:** Insertion Sort ən pis halındadır (4069.67 ms, təsadüfi girişdən təxminən 2 dəfə
  yavaş, çünki bütün cütlər inversiyadadır). Quick_first yenə kvadratikdir (1676.68 ms). Merge Sort
  girişin növündən asılı olmayaraq sabitdir (11.5-18.2 ms aralığında).
- **Median3-ün gözlənilməz davranışı:** Median3 azalan girişdə də kvadratik artım göstərdi:
  4.80 ms-dən 400.33 ms-ə (təxminən 83 dəfə). `first`-dən təxminən 4 dəfə sürətlidir, amma
  problem tam aradan qalxmayıb. Mümkün səbəb: bu reallaşdırmada pivot başa köçürülür və
  partition uzaq elementləri yerləşdirir, bu da massivin strukturunu pozur və alt-massivlərdə
  bölgü yenə balanssız qala bilir. Bunu əlavə təcrübə ilə təsdiq etməmişəm.
- **Stabillik:** Insertion və Merge Sort bütün giriş növlərində stabil çıxdı. Quick Sort stabil
  deyil (artan girişdə `first` pivotla təsadüfi uyğunluq istisnadır, yuxarıdakı qeyd).
- **Pivot seçiminin təsiri (Mövzu 11):** Pivot seçimi Quick Sort-un performansına kəskin təsir
  edir. İlk element sıralı girişdə ən pis bölgü yaradır (hər addımda yalnız 1 element azalır).
  Median-of-three artan girişdə problemi həll edir, amma azalan girişdə tam həll etmir.

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı

### 5.1 Əsas bug/məhdudiyyət

Əsas məhdudiyyət Quick Sort-un rekursiya dərinliyi idi. `first` pivotla sıralı və ya tərs sıralı
girişdə rekursiya dərinliyi N-ə çatır. Python-un defolt rekursiya limiti təxminən 1000-dir,
ona görə N ≥ 1000 üçün `RecursionError` riski var. Bunu `sys.setrecursionlimit(50000)` ilə
aradan qaldırdım. Bu, problemi gizlədir, həll etmir: dərinlik yenə O(n) qalır və çox böyük N-də
yaddaş və ya yığın (stack) daşması mümkündür. Digər məhdudiyyət: median3 azalan girişdə də
kvadratik qaldı (bölmə 4.3). Daha etibarlı həll: təsadüfi pivot, Hoare partition, 3-way partition
və ya kiçik tərəfə rekursiya, böyük tərəfə dövr (belə ki dərinlik O(log n) olsun).

### 5.2 N > 10^7 üçün optimallaşdırma

- **External merge sort:** verilən yaddaşa sığmırsa, diskdə hissə-hissə sıralayıb birləşdirmək.
- **Hibrid alqoritm (introsort/Timsort):** kiçik hissələrdə Insertion Sort (artan girişdə çox sürətlidir),
  böyük hissələrdə Merge/Quick Sort, rekursiya dərinliyi limiti aşanda Heap Sort-a keçid.
- **Rekursiyanın və kopyaların azaldılması:** `arr[:mid]` kimi surətlər əvəzinə indekslərlə işləmək,
  Merge Sort üçün bir dəfə əlavə massiv ayırmaq, rekursiyanı iterativ etmək.
- **Paralel emal:** verilənləri hissələrə bölüb ayrı proseslərdə sıralamaq, sonra birləşdirmək.
- **Daha sürətli mühit:** C/C++ və ya NumPy ilə reallaşdırma.
- **Xüsusi hal:** qiymətlər məhdud aralıqdadırsa, Counting/Radix Sort (O(n)).

### 5.3 AI Şəffaflıq Bəyanatı

Bu işdə süni intellekt (Claude) istifadə olunub.

- **İdeya/plan mərhələsi:** tapşırığın izahı, Variant B-nin seçimi, iş planı.
- **Kod yazımı:** `sorting_algorithms.py`, `test_sorting.py` və `benchmark.py` kodları AI ilə hazırlanıb.
- **Debugging/izah:** Quick Sort-da rekursiya limiti və stabillik məsələlərinin izahı.
- **Sənədləşdirmə:** hesabat strukturu və GitHub-a yükləmə qaydaları üzrə kömək.
- **Nümunə sorğular (promptlar):** "Variant B üçün Insertion, Merge, Quick Sort-u stabillik göstərən
  şəkildə Python-da yaz", "6+ test halı yaz", "benchmark kodu və qrafik hazırla",
  "nəticələrimə əsasən hesabatı doldur".
- Kodu öz kompüterimdə işlətdim, testləri və ölçmələri özüm apardım, nəticələr 4-cü bölmədəki
  cədvəllərdir. Kodun hər funksiyasını başa düşməyə çalışdım və müdafiədə izah edəcəm.