valid_register_data = []
running = True

n = int(input("Nhập số lượng phiếu đăng ký cần xử lý: "))
raw_data = ""

if n <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    running = False
else:
    for v in range(n):
        ticket_input = input(f"Nhập dữ liệu phiếu đăng ký thứ {v + 1}: ")
        if v == n - 1:
            raw_data += ticket_input
        else:
            raw_data += ticket_input + ";"

if running:
    register_data = raw_data.split(";")

    for raw_register_data in register_data:
        raw_register_data = raw_register_data.split("|")
        isValid = True
        
        if len(raw_register_data) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        for i, v in enumerate(raw_register_data):
            raw_register_data[i] = v.strip()
            if not raw_register_data[i]:
                isValid = False

        if not isValid:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        if raw_register_data[3].find("@") < 0:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            isValid = False

        if len(raw_register_data[2]) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            isValid = False

        if not isValid:
            continue

        raw_register_data[0] = raw_register_data[0].title()
        raw_register_data[1] = raw_register_data[1].title()
        raw_register_data[2] = raw_register_data[2].upper()
        raw_register_data[3] = raw_register_data[3].lower()

        raw_register_data.append(raw_register_data[2] + "_" + raw_register_data[1].replace(" ", "-").upper())

        valid_register_data.append(raw_register_data)


    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    for formated_data in valid_register_data:
        print(f"\nHọc viên: {formated_data[0]}")
        print(f"Khóa học: {formated_data[1]}")
        print(f"Mã học viên: {formated_data[2]}")
        print(f"Email: {formated_data[3]}")
        print(f"Mã xác nhận: {formated_data[4]}")