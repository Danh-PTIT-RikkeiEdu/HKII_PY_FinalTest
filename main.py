from library import Library

library = Library()


def main():
    while True:
        choice = input("""
========== LIBRARY MANAGEMENT ==========
1. Add Book
2. View Books
3. Search Book
4. Delete Book
5. Add Student
6. View Students
7. Search Student
8. Delete Student
9. Borrow Book
10. Return Book
0. Exit
==========================================
>> Nhập lựa chọn của bạn (0-10): """)
        match choice:
            case "1":
                library.add_book()
            case "2":
                print("--- Danh Sách Sách ---")
                library.display_books()
            case "3":
                library.find_book()
            case "4":
                library.delete_book()
            case "5":
                library.add_student()
            case "6":
                print("--- Danh Sách Sinh Viên ---")
                library.display_students()
            case "7":
                library.find_student()
            case "8":
                library.delete_student()
            case "9":
                library.borrow_book()
            case "10":
                library.return_book()
            case "0":
                print("Thoát chương trình")
                break
            case _:
                print("Vui lòng nhập đúng chức năng!")


main()
