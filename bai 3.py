LINE = 67 * "-"
""" 
    luồng logic:
        + Đầu vào: là tên bệnh nhân + với tuổi của bệnh nhân
        + Đầu ra: là thông báo của người bệnh nhân đó
    TRƯỚC KHI KIỂM TRA:
        + ta sẽ test xem tên bệnh nhân có hợp lệ 
        + và check xem tuổi có hợp lệ hay không ?
    
    Kiểm tra tuổi bệnh nhân đó xét xem có phải cần vào trong bảng
    xếp hạng hay không ?

    NẾU TUỔI DƯỚI 6 HOẶC TUỔI TỪ 80 TRỞ NÊN THÌ SẼ ƯU TIÊN
    CÒN NGƯỢC LẠI SẼ ĐƯỢC KHÁM THƯỜNG

"""
while True:
    patient_name = input("Vui lòng nhập tên của bệnh nhân: ")
    if ( not patient_name):
        print("Không được để tên bệnh nhân trống !")
        continue
    
    name_without_space = patient_name.replace(" ", "")
    if(not  name_without_space.isalnum()):
        print("Tên bệnh nhân không có ký hiệu đặc biệt !")
        continue

    break

while True:
    patient_age = int(input("Vui lòng nhập tuổi của bệnh nhân đó: "))
    if (patient_age < 0 or patient_age > 150):
        print("Tuổi không được dưới 1 hoặc trên 150 ;;-;")
        continue
    break

result = ""
if (patient_age < 6):
    result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif (patient_age < 80):
    result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
else:
    result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

print(LINE)

print(
    f"Tên bệnh nhân: {patient_name} \n"
    f"Tuổi của bệnh nhân: {patient_age} \n"
    f"Két quả phân luồng: {result} \n"
)
print(LINE)
