import math
def read_list(list_emp):
    if len(list_emp) == 0:
        print("danh sách không tồn tại")
        return
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, value in enumerate(list_emp, start=1):
        flight_id = value["flight_id"]
        passengers = value["passengers"]
        depart_time = value["depart_time"]
        water_tank = math.ceil(passengers/10)
        print(f"{index}. Mã: {flight_id} | Khởi hành: {depart_time} | Số khách: {passengers} | Dự phòng: {water_tank} thùng nước.")
    