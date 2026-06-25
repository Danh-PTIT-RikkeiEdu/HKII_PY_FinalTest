from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # ---------- BOOK ----------

    def add_book(self):
        print("--- Thêm sách ---")
        while True:
            id_input = input("Nhập mã sách: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            for i in range(len(self.books)):
                if id_input == self.books[i].id:
                    print("Mã đã tồn tại vui lòng nhập mã khác")
                    isValid = True
            if isValid == False:
                break

        while True:
            title_input = input("Nhập tên sách: ").strip()
            if title_input == "":
                print("Ô nhập liệu không được để trống")
            else:
                break

        while True:
            author_input = input("Nhập tác giả: ").strip()
            if author_input == "":
                print("Ô nhập liệu không được để trống")
            else:
                break

        while True:
            quantity_input = input("Nhập số lượng: ").strip()
            try:
                quantity_input = int(quantity_input)
                if quantity_input < 0:
                    raise Exception("Số lượng không được âm")
                break
            except ValueError:
                print("Nhập dữ liệu không phải số")
            except Exception as e:
                print(e)

        new_book = Book(id_input, title_input, author_input, quantity_input)
        self.books.append(new_book)

        print(f"Đã thêm mới sách với ID là {id_input}")

    def display_books(self):
        if len(self.books) == 0:
            print("Hiện tại danh sách đang trống")

        for i in range(len(self.books)):
            self.books[i].show_info()

    def find_book(self):
        print("--- Tìm kiếm sách ---")
        while True:
            id_input = input("Nhập mã sách cần tìm: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.books)):
                if id_input == self.books[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                print("Đã tìm thấy sách")
                self.books[found_index].show_info()
                break
            if isValid == False:
                print("Book not found")
                break

    def delete_book(self):
        print("--- Xóa sách ---")
        while True:
            id_input = input("Nhập mã sách cần xóa: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.books)):
                if id_input == self.books[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                del self.books[found_index]
                print(f"Đã xóa sách với ID là {id_input}")
                break
            if isValid == False:
                print("Book not found")
                break

    # ---------- STUDENT ----------

    def add_student(self):
        print("--- Thêm sinh viên ---")
        while True:
            id_input = input("Nhập mã sinh viên: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            for i in range(len(self.students)):
                if id_input == self.students[i].id:
                    print("Mã đã tồn tại vui lòng nhập mã khác")
                    isValid = True
            if isValid == False:
                break

        while True:
            name_input = input("Nhập họ tên: ").strip()
            if name_input == "":
                print("Ô nhập liệu không được để trống")
            else:
                break

        while True:
            class_input = input("Nhập lớp: ").strip()
            if class_input == "":
                print("Ô nhập liệu không được để trống")
            else:
                break

        new_student = Student(id_input, name_input, class_input)
        self.students.append(new_student)

        print(f"Đã thêm mới sinh viên với ID là {id_input}")

    def display_students(self):
        if len(self.students) == 0:
            print("Hiện tại danh sách đang trống")

        for i in range(len(self.students)):
            self.students[i].show_info()

    def find_student(self):
        print("--- Tìm kiếm sinh viên ---")
        while True:
            id_input = input("Nhập mã sinh viên cần tìm: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.students)):
                if id_input == self.students[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                print("Đã tìm thấy sinh viên")
                self.students[found_index].show_info()
                break
            if isValid == False:
                print("Không tìm thấy sinh viên")
                break

    def delete_student(self):
        print("--- Xóa sinh viên ---")
        while True:
            id_input = input("Nhập mã sinh viên cần xóa: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.students)):
                if id_input == self.students[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                del self.students[found_index]
                print(f"Đã xóa sinh viên với ID là {id_input}")
                break
            if isValid == False:
                print("Không tìm thấy sinh viên")
                break

    # ---------- BORROW / RETURN ----------

    def borrow_book(self):
        print("--- Mượn sách ---")
        while True:
            id_input = input("Nhập mã sách cần mượn: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.books)):
                if id_input == self.books[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                try:
                    self.books[found_index].borrow()
                    print(f"Đã mượn sách với ID là {id_input}")
                except Exception as e:
                    print(e)
                break
            if isValid == False:
                print("Book not found")
                break

    def return_book(self):
        print("--- Trả sách ---")
        while True:
            id_input = input("Nhập mã sách cần trả: ").strip().upper()
            if id_input == "":
                print("Ô nhập liệu không được để trống")
            isValid = False
            found_index = 0
            for i in range(len(self.books)):
                if id_input == self.books[i].id:
                    found_index = i
                    isValid = True

            if isValid == True:
                self.books[found_index].return_book()
                print(f"Đã trả sách với ID là {id_input}")
                break
            if isValid == False:
                print("Book not found")
                break
