# Hệ thống xử lý thành viên câu lạc bộ
raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ")
    
    if choice == "1":
        # Chức năng 1: Hiển thị chuỗi dữ liệu gốc
        print("\n--- Dữ liệu gốc ---")
        print(f"Raw input: '{raw_input}'")
        print()
    
    elif choice == "2":
        # Chức năng 2: Chuẩn hóa Họ tên và tính Tuổi
        parts = raw_input.split(";")
        name = parts[0].strip().title()
        year = int(parts[1].strip())
        age = 2026 - year
        
        print("\n--- Thông tin chuẩn hóa ---")
        print(f"Họ tên: {name}")
        print(f"Năm sinh: {year}")
        print(f"Tuổi: {age}")
        print()
    
    elif choice == "3":
        # Chức năng 3: Tạo Mã ID và Email tự động
        parts = raw_input.split(";")
        full_name = parts[0].strip().split()
        year = parts[1].strip()
        
        # Tạo Email
        ho = full_name[0][0].lower()
        ten_dem = full_name[1][0].lower() if len(full_name) > 2 else ""
        ten_chinh = full_name[-1].lower()
        email = f"{ho}{ten_dem}{ten_chinh}@company.com"
        
        # Tạo Mã ID
        ma_id = full_name[-1].upper() + year[-2:]
        
        print("\n--- Thẻ thành viên ---")
        print("┌─────────────────────────────┐")
        print(f"│ Mã ID:      {ma_id:<20} │")
        print(f"│ Email:      {email:<20} │")
        print("└─────────────────────────────┘")
        print()
    
    elif choice == "4":
        # Chức năng 4: Thoát chương trình
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break
    
    else:
        # Xử lý ngoại lệ
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        print()
