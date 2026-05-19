users_id=[]
for employer_number in range(1,4):
    try:
        print("--- THÔNG TIN NHÂN VIÊN ", employer_number ,"---")
        employer_id = (input("Nhập mã nhân viên: ")).strip()
        employer_name = input("Nhập họ và tên nhân viên: ").strip()
        department = input("Nhập phòng ban công tác: ").strip()
        print('-----------------------------------------')

        if not employer_id or not employer_name:
            raise ValueError("[CẢNH BẢO] Dữ liệu tên hoặc mã không hợp lệ\n")

        if employer_id in users_id : 
            raise ValueError("[CẢNH BẢO] Mã nhân viên không được trùng\n")

        users_id.append(employer_id)
            

        print("--- PHIẾU HỒ SƠ ", employer_number ,"---")
        print("Mã nhân viên: ",employer_id)
        print("Tên nhân viên: ",employer_name)
        print("Phòng ban: ",department)
        print('----------------------------------------\n')

    except ValueError as e:
        print(f"{e}")



