# ===== قراءة المستخدمين من الملف =====
def load_users():
    users = {}

    try:
        file = open("users.txt", "r")

        for line in file:
            username, password, gender = line.strip().split(",")
            users[username] = (password, gender)

        file.close()

    except:
        pass

    return users


print("=== Library Login System ===")

users = load_users()

username = input("Enter username: ")
password = input("Enter password: ")
gender = input("Enter gender (Male/Female): ")


# ===== التحقق من صحة الإدخال =====

# الاسم حروف فقط
if not username.isalpha():
    print("Login Failed - invalid username")
    exit()

# كلمة المرور أرقام فقط
if not password.isdigit():
    print("Login Failed - password must be numbers")
    exit()

# الجنس محدد فقط
if gender not in ["Male", "Female"]:
    print("Login Failed - invalid gender")
    exit()


# ===== التحقق من الحساب =====
if username in users:
    saved_password, saved_gender = users[username]

    if password == saved_password and gender == saved_gender:
        print("Login successful")
        print("Welcome", username)
    else:
        print("Login Failed")

else:
    print("User not found")
