print("---- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ----")

ten_benh_nhan = input("Nhập tên bệnh nhân: ")
ma_bn = input("Nhập mã bệnh nhân: ")
khoa = input("Nhập khoa/phòng khám chỉ định: ")

ma_phieu = "PK" + ma_bn + str(len(ten_benh_nhan))

print("\n---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----")
print("Bệnh nhân:", ten_benh_nhan)
print("Mã BN:", ma_bn)
print("Chuyển tới:", khoa)
print("Mã Phiếu Khám:", ma_phieu)
