from core.logistics import read_list
from core.manager import create_flight
from utils.time_helper import landing_time
from utils.file_helper import add_file_logs
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
def main():
    while True:
        print("""
        ===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
        1. Hiển thị lịch trình và Thống kê hậu cần
        2. Tiếp nhận chuyến bay mới
        3. Tính thời gian hạ cánh dự kiến (ETA)
        4. Khởi tạo thư mục lưu trữ log hệ thống
        5. Thoát chương trình
        ==================================================
        """)
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print("Mời bạn nhập lại 1-5, sai định dạng")
            continue
        match choice:
            case 1:
                read_list(flights)
            case 2:
                create_flight(flights)
            case 3:
                landing_time(flights)
            case 4:
                add_file_logs()
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không tồn tại")
main()