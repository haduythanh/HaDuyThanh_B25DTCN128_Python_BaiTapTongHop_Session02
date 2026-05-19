full_name = input("Tên bệnh nhân: ")
birth_year = int(input("Năm sinh: "))
sick_day = int(input("Số ngày bị bệnh: "))
temperature = float(input("Nhiệt độ cơ thể (°C): "))
expense = float(input("Chi phí khám: "))

if full_name == " " or (birth_year < 1900 or birth_year) > 2026 or (temperature < 30 or temperature > 45) or (expense < 0) or (temperature < 0):
    print("Nhập sai dữ liệu")
else:
    age = 2026 - birth_year
    print("Tuoi benh nhan la: ", age)
    print("Phu Phi: ",expense*0.1)
    print("Chi Phi", expense + expense*0.1)

    if temperature > 38 and sick_day > 3:
        print("Nguy hiem")
    elif temperature > 38:
        print("Sot cao")
    elif temperature > 37.5:
        print("Sot nhe")
    else:
        print("Binh thuong")
    