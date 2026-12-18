# Tapşırıq 1. Node sinfinin yaradılması: Hər bir tək qutunun ştampını təyin edirik
class Node:
    def __init__(self, data):
        self.data = data     # Qutunun içində saxlanılan əsas rəqəm dəyəri
        self.next = None     # Növbəti qutunun ünvanını göstərən ox (başlanğıcda boşdur)

# Əsas LinkedList sinfi: Bütün qutuları idarə edən mərkəzi sinif
class LinkedList:
    def __init__(self):
        self.head = None     # Siyahının haradan başladığını göstərən başlanğıc nöqtəsi

    # Köməkçi metod: Siyahıdakı bütün qutuları oxuyub ardıcıl şəkildə ekrana çap edir
    def display(self):
        current = self.head  # Səyyahımızı siyahının əvvəlindən başlayırıq
        elements = []        # Oxunan rəqəmləri yığmaq üçün boş siyahı açırıq
        while current:       # Səyyah mövcud olduğu müddətcə dövrü davam etdiririk
            elements.append(str(current.data))  # Qutudakı rəqəmi mətnə çevirib əlavə edirik
            current = current.next             # Səyyahı növbəti qutuya ötürürük
        print(" -> ".join(elements) + " -> None" if elements else "List is empty")

    # Tapşırıq 2. Siyahının sonuna element əlavə edilməsi (Append)
    def append(self, data):
        new_node = Node(data)  # Gələn məlumatdan yeni qutu yaradırıq
        if not self.head:      # Əgər siyahı ümumiyyətlə boşdursa:
            self.head = new_node  # Yeni qutu birbaşa başlanğıc (head) olur
            return             # Funksiyanı burada bitiririk
        current = self.head    # Siyahı boş deyilsə, sonuncunu tapmaq üçün səyyahı başa qoyuruq
        while current.next:    # Qutunun oxu (next) boş olana qədər irəliləyirik
            current = current.next
        current.next = new_node  # Tapılan sonuncu qutunun oxunu yeni qutuya bağlayırıq

    # Tapşırıq 3. Siyahının əvvəlinə element əlavə edilməsi (Prepend)
    def prepend(self, data):
        new_node = Node(data)      # Gələn məlumatdan yeni qutu yaradırıq
        new_node.next = self.head  # Yeni qutunun oxunu köhnə birinci elementə yönəldirik
        self.head = new_node       # Siyahının başlanğıcını dəyişib yeni qutunun üzərinə qoyuruq

    # Tapşırıq 4. Verilmiş elementdən sonra əlavə etmə (Insert After)
    def insert_after(self, target_data, data):
        current = self.head    # Səyyahı başlanğıcda qoyuruq
        while current and current.data != target_data:  # Hədəf rəqəmi tapana qədər irəliləyirik
            current = current.next
        if current:            # Əgər hədəf qutu tapılıbsa:
            new_node = Node(data)          # Yeni qutu yaradırıq
            new_node.next = current.next   # Yeni qutunun oxunu o biri tərəfdəkinə bağlayırıq
            current.next = new_node        # Hədəfin oxunu yeni qutuya yönəldirik

    # Tapşırıq 5. Element silmə
    def delete(self, key):
        current = self.head    # Səyyahı başa qoyuruq
        if current and current.data == key:  # Silinəcək element elə başdakıdırsa:
            self.head = current.next         # Head-i növbəti elementə ötürürük, başdakı silinir
            current = None                   # Yaddaşı təmizləyirik
            return
        prev = None                          # Əvvəlki qutunu izləmək üçün dəyişən açırıq
        while current and current.data != key:  # Silinəcək elementi axtarırıq
            prev = current
            current = current.next
        if not current:                      # Əgər element tapılmadısa:
            return
        prev.next = current.next             # Əvvəlkinin oxunu silinənə deyil, sonrakına bağlayırıq
        current = None                       # Yaddaşı təmizləyirik

    # Tapşırıq 6. Axtarış: search(value)
    def search(self, value):
        current = self.head    # Səyyahı başa qoyuruq
        while current:         # Siyahını başdan axıra gəzirik
            if current.data == value:  # Əgər axtarılan dəyər tapıldısa:
                print("Element tapıldı.")  # Tələb olunan mesajı yazdırırıq
                return True        # True qaytarıb çıxırıq
            current = current.next
        print("Element tapılmadı.")     # Dövr bitdi və tapılmadısa
        return False           # False qaytarırıq

    # Tapşırıq 7. Uzunluğun hesablanması
    def get_length(self):
        count = 0              # Addımları saymaq üçün sıfırdan sayğac açırıq
        current = self.head    # Səyyahı başa qoyuruq
        while current:         # Hər bir qutudan keçdikdə:
            count += 1         # Sayğacın qiymətini 1 vahid artırırıq
            current = current.next
        print(f"List length = {count}")  # Tələb olunan formatda uzunluğu çap edirik
        return count           # Nəticəni qaytarırıq

    # Tapşırıq 8. Maksimum və minimum element
    def find_min_max(self):
        if not self.head:      # Siyahı boşdursa:
            print("Siyahı boşdur.")
            return
        max_val = self.head.data  # İlkin maksimum olaraq birinci elementi götürürük
        min_val = self.head.data  # İlkin minimum olaraq birinci elementi götürürük
        current = self.head.next  # Səyyahı ikinci elementdən davam etdiririk
        while current:            # Qutuları tək-tək yoxlayırıq
            if current.data > max_val:  # Cari dəyər maksimumdan böyükdürsə:
                max_val = current.data  # Maksimumu yeniləyirik
            if current.data < min_val:  # Cari dəyər minimumdan kiçikdirsə:
                min_val = current.data  # Minimumu yeniləyirik
            current = current.next
        print(f"Maksimum element: {max_val}")  # Nəticəni çap edirik
        print(f"Minimum element: {min_val}")  # Nəticəni çap edirik

    # Tapşırıq 9. Siyahını tərsinə çevirmək
    def reverse(self):
        prev = None            # Əvvəlki elementin ünvanını saxlayır (başda boşdur)
        current = self.head    # Səyyah başlanğıcdadır
        while current:         # Siyahı bitənə qədər dövr edirik
            next_node = current.next  # Növbəti qutunu itirməmək üçün saxlayırıq
            current.next = prev       # Qutunun oxunu əks tərəfə çeviririk
            prev = current            # prev-i bir addım irəli aparırıq
            current = next_node       # current-i yadda saxladığımız növbətiyə keçiririk
        self.head = prev       # Sonda head-i tərsinə çevrilmiş zəncirin yeni başına qoyuruq


# Tapşırıq 10 (Challenge). Tələbə qeydiyyat sistemi üçün Node sinfi
class StudentNode:
    def __init__(self, student_id, student_name, gpa):
        self.student_id = student_id      # Tələbənin nömrəsi
        self.student_name = student_name  # Tələbənin adı
        self.gpa = gpa                    # Tələbənin orta balı
        self.next = None                  # Növbəti tələbə qutusuna gedən ox

# Tapşırıq 10 (Challenge). Tələbə qeydiyyat sistemi sinfi
class StudentRegistry:
    def __init__(self):
        self.head = None                  # Qeydiyyatın başlanğıc nöqtəsi

    # Tapşırıq 10 - Əməliyyat 1: Tələbə əlavə et
    def add_student(self, student_id, student_name, gpa):
        new_node = StudentNode(student_id, student_name, gpa)  # Yeni tələbə qutusu yaradırıq
        if not self.head:                 # Siyahı boşdursa:
            self.head = new_node          # Başlanğıc edirik
            return
        current = self.head
        while current.next:               # Sonuncunu tapana qədər irəliləyirik
            current = current.next
        current.next = new_node           # Sonuncunun arxasına bağlayırıq

    # Tapşırıq 10 - Əməliyyat 2: Tələbə sil
    def delete_student(self, student_id):
        current = self.head
        if current and current.student_id == student_id:  # Başdakı tələbədirsə:
            self.head = current.next      # Head-i ötürürük
            return
        prev = None
        while current and current.student_id != student_id:  # ID-yə görə axtarırıq
            prev = current
            current = current.next
        if current:
            prev.next = current.next      # Zəncirdən çıxarıb silirik

    # Tapşırıq 10 - Əməliyyat 3: Bütün tələbələri göstər
    def display_students(self):
        current = self.head
        while current:                    # Bütün tələbələri gəzib məlumatlarını çap edirik
            print(f"ID: {current.student_id}, Ad: {current.student_name}, GPA: {current.gpa}")
            current = current.next

    # Tapşırıq 10 - Əməliyyat 4: GPA > 80 olanları göstər
    def show_high_gpa(self):
        current = self.head
        while current:
            if current.gpa > 80:          # Yalnız balı 80-dən yuxarı olanları seçirik
                print(f"ID: {current.student_id}, Ad: {current.student_name}, GPA: {current.gpa}")
            current = current.next

    # Tapşırıq 10 - Əməliyyat 5: Ada görə axtarış et
    def search_by_name(self, name):
        current = self.head
        while current:
            if current.student_name.lower() == name.lower():  # Böyük/kiçik hərf fərqinə baxmadan yoxlayırıq
                print(f"Tapıldı -> ID: {current.student_id}, Ad: {current.student_name}, GPA: {current.gpa}")
            current = current.next

    # Tapşırıq 10 - Əməliyyat 6: Siyahıdakı tələbələrin sayını göstər
    def get_count(self):
        count = 0
        current = self.head
        while current:                    # Hər tələbədən keçdikdə sayğacı artırırıq
            count += 1
            current = current.next
        return count                      # Yekun sayı qaytarırıqum


# Test bloku (Kompilyatorda nəticəni görmək üçün)
if __name__ == "__main__":
    print(" Tapşırıq 1 & 2 Testi ")
    ml = LinkedList()
    ml.append(10)
    ml.append(20)
    ml.append(30)
    ml.append(40)
    ml.display()

    print("\n Tapşırıq 3 Testi ")
    ml.prepend(5)
    ml.display()

    print("\n Tapşırıq 4 Testi ")
    ml.insert_after(20, 25)
    ml.display()

    print("\n Tapşırıq 5 Testi ")
    ml.delete(30)
    ml.display()

    print("\n Tapşırıq 6 Testi ")
    ml.search(20)
    ml.search(99)

    print("\n Tapşırıq 7 Testi ")
    ml.get_length()

    print("\n Tapşırıq 8 Testi ")
    ml2 = LinkedList()
    for val in [23, 8, 91, 15, 42]:
        ml2.append(val)
    ml2.find_min_max()

    print("\n Tapşırıq 9 Testi ")
    ml2.reverse()
    ml2.display()

    print("\n Tapşırıq 10 Testi ")

    registry = StudentRegistry()
    registry.add_student(101, "Ali", 85)
    registry.add_student(102, "Aysel", 75)
    registry.add_student(103, "Nicat", 92)
    
    print("Bütün tələbələr:")
    registry.display_students()
    
    print("GPA > 80 olanlar:")
    registry.show_high_gpa()
    
    print("Ada görə axtarış (Nicat):")
    registry.search_by_name("Nicat")
    
    print(f"Ümumi tələbə sayı: {registry.get_count()}")
    
    registry.delete_student(102)
    print("Aysel silindikdən sonra tələbələr:")
    registry.display_students()