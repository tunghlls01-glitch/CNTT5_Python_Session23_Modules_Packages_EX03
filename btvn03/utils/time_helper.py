from datetime import datetime, timedelta
def landing_time(flight_list):
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    flag = False
    for value in flight_list:
        if value["flight_id"] == flight_id:
            depart_time = datetime.strptime(value["depart_time"], "%Y-%m-%d %H:%M:%S")
            eta = depart_time + timedelta(minutes=value["duration_min"])
            print(f"Chuyến bay {flight_id} cất cánh lúc: {value["depart_time"]}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")
            return
    if not flag:
        print("Không tìm thấy chuyến bay.")

