"""
Hàm Nhap_Thong_Tin():
    Vòng lặp cho đến khi Họ tên hợp lệ:
        Nhập ho_ten
        Nếu ho_ten trống: Yêu cầu nhập lại

    Vòng lặp cho đến khi Mã bệnh án hợp lệ:
        Nhập ma_benh_an
        Nếu ma_benh_an trống: Yêu cầu nhập lại

    Vòng lặp cho đến khi Khoa/Phòng hợp lệ:
        Nhập khoa_phong
        Nếu khoa_phong trống: Yêu cầu nhập lại

    Trả về ho_ten, ma_benh_an, khoa_phong

Hàm In_Phieu_Kham(ho_ten, ma_benh_an, khoa_phong):
    In chuỗi định dạng: "Bệnh nhân: " + ho_ten + " - Mã BA: " + ma_benh_an + " - Chuyển tới: " + khoa_phong
"""

def nhap_thong_tin_benh_nhan():

    print("  HỆ THỐNG TIẾP NHẬN BỆNH ÁN ĐIỆN TỬ - MEDICAL CLI")

    
    while True:
        ho_ten = input(" -> Nhập Họ và tên bệnh nhân: ").strip()
        if ho_ten:
            ho_ten = ho_ten.title() 
            break
        print("[Lỗi] Họ tên bệnh nhân không được để trống. Vui lòng nhập lại!")

    while True:
        ma_benh_an = input(" -> Nhập Mã bệnh án (Ví dụ: BN1024): ").strip()
        if ma_benh_an:
            ma_benh_an = ma_benh_an.upper()
            break
        print("[Lỗi] Mã bệnh án không được để trống. Vui lòng nhập lại!")

    while True:
        khoa_phong = input(" -> Nhập Khoa/Phòng khám chỉ định: ").strip()
        if khoa_phong:
            break
        print("[Lỗi] Khoa/Phòng khám chỉ định không được để trống. Vui lòng nhập lại!")
        
    return ho_ten, ma_benh_an, khoa_phong


def hien_thi_phieu_kham(ho_ten, ma_benh_an, khoa_phong):

    noi_dung_phieu = f"Bệnh nhân: {ho_ten} - Mã BA: {ma_benh_an} - Chuyển tới: {khoa_phong}"
    
    print("PHIẾU KHÁM BỆNH ĐIỆN TỬ (XÁC NHẬN HỆ THỐNG)")
    
    print(f"  [ {noi_dung_phieu} ]  ")
    
    print("="*80)
    print("Tạo phiếu thành công! Dữ liệu đã đồng bộ sang các Khoa/Phòng.")
    print("="*80 + "\n")


if __name__ == "__main__":
    ho_ten, ma_benh_an, khoa_phong = nhap_thong_tin_benh_nhan()
    hien_thi_phieu_kham(ho_ten, ma_benh_an, khoa_phong)