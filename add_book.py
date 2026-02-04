# ===== إضافة كتاب =====

print("=== Add Book System ===")

name = input("Enter book name: ")
author = input("Enter author name: ")
year = input("Enter year: ")


# ===== التحقق من الإدخال =====

# اسم الكتاب حروف ومسافات فقط
if not name.replace(" ", "").isalpha():
    print("Book add failed - invalid book name")
    exit()

# اسم المؤلف حروف فقط
if not author.isalpha():
    print("Book add failed - invalid author name")
    exit()

# السنة أرقام فقط
if not year.isdigit():
    print("Book add failed - invalid year")
    exit()


# ===== حفظ في الملف =====
file = open("books.txt", "a")
file.write(name + "," + author + "," + year + "\n")
file.close()

print("Book added successfully")
