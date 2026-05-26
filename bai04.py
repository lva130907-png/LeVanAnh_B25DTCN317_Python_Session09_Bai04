""" 
Input:
    - choose: lựa chọn menu chính (string)
    - choose_two: lựa chọn menu cập nhật (string)
    - new_id_order: mã đơn hàng (string)
    - new_status_order: trạng thái đơn hàng (string)
    - update_index, del_index: vị trí đơn hàng (int)

Output:
    - Hiển thị danh sách đơn hàng
    - Thông báo thêm/sửa/xóa thành công
    - Thống kê số lượng đơn hàng theo trạng thái
    - Thông báo lỗi nếu dữ liệu không hợp lệ
    - Thoát chương trình

Đề xuất giải pháp
    - Dùng while True để tạo menu lặp
    - Dùng append() để thêm đơn hàng
    - Dùng pop() để xóa đơn hàng theo vị trí
    - Dùng enumerate() để hiển thị STT
    - Dùng split() để tách trạng thái đơn hàng
    - Dùng strip() và upper() để chuẩn hóa dữ liệu
    - Kiểm tra vị trí hợp lệ trước khi sửa/xóa

Thiết kế thuật toán
    B1: Khởi tạo danh sách đơn hàng
    B2: Hiển thị menu chính
    B3:
    - Chọn 1 → Hiển thị danh sách
    - Chọn 2 → Hiển thị menu cập nhật
        + Thêm đơn hàng
        + Sửa đơn hàng
        + Xóa đơn hàng
        + Quay lại menu chính
    - Chọn 3 → Thống kê trạng thái đơn hàng
    - Chọn 4 → Thoát chương trình
    B4: Nếu nhập sai → báo lỗi và hiển thị lại menu

 """

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED",
    "GE004 - PENDING"
]

while True:
    print(""" 
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
 """)
    choose = input("Nhập lựa chọn của bạn: ")
    if choose == "1":
        if order_list == []:
            print("Danh sách đơn hàng hiện đang trống")
        else:
            print("Danh sách đơn hàng hiện tại: ")
            for index, order in enumerate(order_list):
                print(f"{index+1}. {order}")
    elif choose == "2":
        while True:
            print(""" 
            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
            1. Thêm đơn hàng mới
            2. Sửa đơn hàng theo vị trí
            3. Xóa đơn hàng theo vị trí
            4. Quay lại menu chính
            """)
            choose_two = input("Nhập lựa chọn của bạn: ")
            if choose_two == "1":
                new_id_order = input("Nhập mã đơn hàng: ").strip().upper()
                if new_id_order == "":
                    print("Mã đơn hàng không được để trống")
                else:
                    new_status_order = input("Nhập trạng thái đơn hàng (PENDING/DELIVERING/COMPLETED/CANCELLED) ").strip().upper()
                    if new_status_order == "" or new_status_order not in ["PENDING", "DELIVERING", "COMPLETED", "CANCELLED"]:
                        print("Trạng thái không hợp lệ!")
                    else:
                        new_order = new_id_order + " - " + new_status_order
                        print("Thêm thành công!")
                        order_list.append(new_order)
            elif choose_two == "2":
                update_index = int(input("Nhập vị trí đơn hàng cần sửa: "))

                if update_index < 1 or update_index > len(order_list):
                    print("Vị trí không hợp lệ!")
                else:
                    new_id_order = input("Nhập mã đơn hàng: ").strip().upper()

                    if new_id_order == "":
                        print("Mã đơn hàng không được để trống")
                    else:
                        new_status_order = input("Nhập trạng thái đơn hàng: ").strip().upper()

                        if new_status_order not in ["PENDING","DELIVERING","COMPLETED","CANCELLED"]:
                            print("Trạng thái không hợp lệ!")
                        else:
                            new_order = new_id_order + " - " + new_status_order

                            order_list[update_index - 1] = new_order

                            print("Cập nhật thành công!")
            elif choose_two == "3":
                del_index = int(input("Nhập vị trí đơn hàng cần xóa: "))

                if del_index < 1 or del_index > len(order_list):
                    print("Vị trí không hợp lệ!")
                else:
                    deleted_order = order_list.pop(del_index - 1)
                    print("Đã xóa:", deleted_order)

            elif choose_two == "4":
                break
    elif choose == "3":
        count_pending = 0
        count_delivering = 0
        count_completed = 0
        count_cancelled = 0

        for order in order_list:
            split_order = order.split("-")

            status_order = split_order[1].strip()

            if status_order == "PENDING":
                count_pending += 1
            elif status_order == "DELIVERING":
                count_delivering += 1
            elif status_order == "COMPLETED":
                count_completed += 1
            else:
                count_cancelled += 1

        print("===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING: ", count_pending)
        print("DELIVERING: ",count_delivering)
        print("COMPLETED: ",count_completed)
        print("CANCELLED: ", count_cancelled)
        print("Tổng số đơn hàng: ", count_pending + count_delivering + count_completed + count_cancelled )

    elif choose == "4":
        print("Thoát chương trình")
        break