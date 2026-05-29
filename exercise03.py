# phân tích:
# Input: Chuỗi raw_date chứa lỗi định dạng, phân tách nhân viên bằng dấu | và phân tách thuộc tính bằng dấu ;
# Output: menu 4 chức năng hiển thị dữ liệu góc, xuất báo cáo đã chuẩn hóa, tìm kiếm thông tin theo ID và thoát chương trình

# giải pháp xử lý:
# dùng .split('|') và .split(';') để bóc tách trường dữ liệu
# dùng .strip() loại bỏ khoảng trắng hai đầu .upper() cho mã ID và phòng ban
# Xử lý họ tên: dùng .split() để cắt rời các từ, sau đó dùng .capitalize() viết hoa chữ cái đầu và nối lai bằng " ".join() nhằm xóa triệt để khoảng trắng thừa ở giữa

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
"""
BẮT ĐẦU
     1. Khai báo chuỗi dữ liệu thô ban đầu
    raw_data = "emp-001; nguyen van a ;0987654321;sale | ..."
    
     2. Tạo một danh sách rỗng để lưu tất cả dữ liệu sau khi làm sạch
    danh_sach_nhan_vien = []

     BƯỚC 1: TIỀN XỬ LÝ CHUẨN HÓA DỮ LIỆU (CHẠY TỰ ĐỘNG TỪ TRÊN XUỐNG)
  
    Cắt chuỗi raw_data thành danh sách các cụm bằng dấu '|'
    
    Vòng lặp chạy qua từng cụm_nhân_viên:
        Cắt cụm_nhân_viên thành các trường nhỏ bằng dấu ';' -> Được mảng 'thuoc_tinh'
        Nếu mảng 'thuoc_tinh' có ít hơn 4 phần tử:
            Bỏ qua cụm này (chạy tiếp cụm sau)
            
        # Chuẩn hóa Mã ID
        Mã ID = lấy phần tử thứ nhất, xóa khoảng trắng 2 đầu, viết hoa hết
        
        # Chuẩn hóa Họ tên (Xóa khoảng trắng thừa ở giữa)
        Mảng từ = cắt phần tử thứ hai theo khoảng trắng
        Mảng từ viết hoa = []
        Vòng lặp chạy qua từng từ trong Mảng từ:
            Từ viết hoa đầu = viết hoa chữ cái đầu của từ đó
            Nạp Từ viết hoa đầu vào Mảng từ viết hoa
        Họ tên = Nối các từ trong Mảng từ viết hoa lại bằng một khoảng trắng
        
        Chuẩn hóa Số điện thoại
        Số ĐT thô = lấy phần tử thứ ba, xóa khoảng trắng, dấu '-', dấu '.'
        Nếu Số ĐT thô không phải là số hoàn toàn:
            Số ĐT sạch = "Invalid Format"
        Ngược lại:
            Nếu Số ĐT thô không bắt đầu bằng số 0:
                Số ĐT thô = thêm số '0' vào đằng trước
            Năm số đầu = cắt lấy 5 ký tự đầu của Số ĐT thô
            Số ký tự còn lại = độ dài Số ĐT thô trừ đi 5
            Số ĐT sạch = Năm số đầu + (chuỗi ký tự '*' nhân với Số ký tự còn lại)
            
         Chuẩn hóa Phòng ban
        Phòng ban = lấy phần tử thứ tư, xóa khoảng trắng 2 đầu, viết hoa hết
        
        # Gom thông tin và lưu trữ
        Tạo mảng 'mot_nguoi' gồm: [Mã ID, Họ tên, Số ĐT sạch, Phòng ban]
        Nạp mảng 'mot_nguoi' vào danh_sach_nhan_vien

    # BƯỚC 2: CHẠY VÒNG LẶP MENU ĐIỀU KHIỂN
    Vòng lặp vô hạn (True):
        In ra giao diện Menu gồm 4 chức năng (1, 2, 3, 4)
        Nhập lua_chon từ bàn phím (Xóa khoảng trắng 2 đầu)
        
        Nếu lua_chon == '1':
            In ra chuỗi dữ liệu gốc raw_data ban đầu
            
        Nếu lua_chon == '2':
            In tiêu đề bảng (MÃ ID, HỌ VÀ TÊN, SỐ ĐIỆN THOẠI, PHÒNG BAN)
            Vòng lặp chạy qua từng nhân viên trong danh_sach_nhan_vien:
                In ra các thông tin theo vị trí 0, 1, 2, 3 và căn lề thẳng hàng
                
        Nếu lua_chon == '3':
            Nhập ma_tim từ bàn phím (Xóa khoảng trắng, viết hoa hết)
            Đặt biến tim_thay = False
            
            Vòng lặp chạy qua từng nhân viên trong danh_sach_nhan_vien:
                Nếu mã ở vị trí 0 của nhân viên trùng với ma_tim:
                    In chi tiết thông tin của nhân viên đó
                    Đặt biến tim_thay = True
                    Dừng vòng lặp tìm kiếm (Break)
                    
            Nếu tim_thay == False:
                In ra thông báo "Không tìm thấy nhân viên"
                
        Nếu lua_chon == '4':
            In ra câu chào "Thoát chương trình"
            Dừng vòng lặp Menu (Break)
            
        Trường hợp còn lại (Người dùng nhập sai):
            In ra cảnh báo "Lựa chọn không hợp lệ, vui lòng nhập lại!"
KẾT THÚC


"""

raw_date = "emp-001; nguyen van a ;0987654321;sale | emp-002; Tran Thi B; 0912-563-878 | mkt | EMP-003 ; le van c ; 0945abc123 ; IT "

danh_sach_nhan_vien = []
cac_cum_thanh_vien = raw_date.split("|")

for cum in cac_cum_thanh_vien:
    thuoc_tinh = cum.split(";")

    if len(thuoc_tinh) < 4:
        continue
    
    ma_id = thuoc_tinh[0].strip().upper()

    chuoi_ten_tho = thuoc_tinh[1].split()
    danh_sach_tu_viet_hoa = []
    for tu in chuoi_ten_tho:
        tu_viet_hoa = tu.capitalize()
        danh_sach_tu_viet_hoa.append(tu_viet_hoa)
    ho_ten = " ".join(danh_sach_tu_viet_hoa)

    sdt_raw = thuoc_tinh[2].strip()
    sdt_raw = sdt_raw.replace("-", "")
    sdt_raw = sdt_raw.replace(".", "")
    sdt_raw = sdt_raw.replace(" ", "")


    if sdt_raw.isdigit() == False:
        so_dien_thoai = "Invalid Format"
    else:
        if sdt_raw.startswith("0") == False:
            sdt_raw = "0" + sdt_raw
        nam_so_dau = sdt_raw[0:5]
        cac_so_con_lai = len(sdt_raw) - 5
        so_dien_thoai = nam_so_dau + ("*" * cac_so_con_lai)
        
    phong_ban = thuoc_tinh[3].strip().upper()
    
    mot_nguoi = [ma_id, ho_ten, so_dien_thoai, phong_ban]
    danh_sach_nhan_vien.append(mot_nguoi)

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ RIKKEI =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if lua_chon == "1":
        print("\n[Chuỗi dữ liệu thô ban đầu]:")
        print(raw_date)

    elif lua_chon == "2":
        print("\nMÃ ID\tHỌ VÀ TÊN\tSỐ ĐIỆN THOẠI\tPHÒNG BAN")
        for nv in danh_sach_nhan_vien:
            print(nv[0] + "\t" + nv[1] + "\t" + nv[2] + "\t" + nv[3])


    elif lua_chon == "3":
        ma_tim_kiem = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        tim_thay = False


        for nv in danh_sach_nhan_vien:
            if nv[0] == ma_tim_kiem:
                print("\n--- THÔNG TIN NHÂN VIÊN ĐƯỢC TÌM THẤY ---")
                print("Mã ID     :", nv[0])
                print("Họ tên    :", nv[1])
                print("Số ĐT     :", nv[2])
                print("Phòng ban :", nv[3])
                tim_thay = True
                break

        if tim_thay == False:
            print("\n Không tìm thấy nhân viên nào có mã vừa nhập!")
            
    elif lua_chon == "4":
        print("\n Bạn đã thoát chương trình thành công!")
        break
        
    else:
        print("\nBạn nhập sai rồi, vui lòng chỉ gõ số từ 1 đến 4 nhé!")