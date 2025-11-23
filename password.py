import random
# Các tập ký tự dùng để tạo mật khẩu
letters = "abcdefghijklmnopqrstuvwxyz"
numbers = "0123456789"
symbols = "!@#$%^&*()"
while True:
    count = input("enter password count: ")
    try:
        nun = int(count)  # Chuyển sang số nguyên
        if nun <= 0:  # Kiểm tra điều kiện số lượng
            print("must be a positive interger")
        else:
            break
    except ValueError as e:  # Bắt lỗi nhập không phải số
        print(f"Value must be an interger: {e}")
requireall = input("Require all type? (y/n): ")
while True:
    if requireall != "y" and requireall != "n":  # Chỉ được nhập y hoặc n
        print("Error, type again")
        requireall = input("Require all type? (y/n): ")
    else:
        break
while True:
    passlen = input("Enter password length (must be >=4): ")
    try:
        num = int(passlen)
        # Nếu yêu cầu đầy đủ loại ký tự thì độ dài phải >= 4
        if num >= 4 and requireall == 'y':
            print("Your password length: ", passlen)
            break
        # Nếu không yêu cầu đủ loại thì chỉ cần độ dài khác 0
        elif requireall == 'n' and num != 0:
            print("Your password length: ", passlen)
            break
        else:
            print("Password length invalid")
    except ValueError:
        print("Password length invalid")
for j in range(int(count)):  # Tạo số lượng mật khẩu theo yêu cầu
    password = ""
    if requireall == "y":  # Trường hợp bắt buộc phải có đủ loại ký tự
        # Thêm 1 ký tự chữ thường
        password += random.choice(letters)
        # Thêm 1 ký tự số
        password += random.choice(numbers)
        # Thêm 1 ký tự đặc biệt
        password += random.choice(symbols)
        # Thêm 1 ký tự chữ hoa
        password += random.choice(letters.upper())
        # Thêm các ký tự ngẫu nhiên cho đủ độ dài
        for i in range(int(passlen)-4):
            password += random.choice(letters + numbers + symbols + letters.upper())
    elif requireall == "n":  # Không bắt buộc đủ loại
        for i in range(int(passlen)):
            password += random.choice(letters + numbers + symbols + letters.upper())
    print("Your password is: ", password)
