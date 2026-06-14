from datetime import datetime
def check_duplicate_id(flight_id, flight_list):
    for value in flight_list:
        if flight_id == value["flight_id"]:
            return True
    return False
def create_flight(flight_list):
    flight_id = input("Nhập mã chuyến bay: ").strip().upper()
    if check_duplicate_id(flight_id, flight_list):
        print("Mã đã tồn tại trong danh sách")
        return
    while True:
        try:
            passengers = int(input("Nhập số lượng hành khách: "))
            if passengers <= 0:
                print("Số lượng khách lớn hơn 0")
                continue
        except ValueError:
            print("Danh sách nhập sai định dạng, mời bạn nhập lại")
            continue
        break
    while True:
        try:
            depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
            datetime.strptime(depart_time,"%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
            continue
        break
    while True:
        try:
            duration_min = int(input("Nhập số phút bay: "))
        except ValueError:
            print("Nhập sai định dạng")
            continue
        break
    flight_list.append( 
        {
            "flight_id": flight_id, 
            "passengers": passengers, 
            "depart_time": depart_time, 
            "duration_min": duration_min
        }
    )
    print(f">> Thêm chuyến bay {flight_id} thành công!")
