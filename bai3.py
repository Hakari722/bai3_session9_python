# Bắt đầu chương trình

# Tạo danh sách order_list

# Lặp vô hạn:
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu nhập sai kiểu dữ liệu:
#         Báo lỗi
#         Quay lại menu

#     Nếu chọn 1:
#         Nếu danh sách rỗng:
#             Thông báo danh sách trống
#         Ngược lại:
#             Duyệt và hiển thị danh sách

#     Nếu chọn 2:
#         Nhập mã đơn hàng
#         Chuẩn hóa dữ liệu
#         Thêm vào danh sách

#     Nếu chọn 3:
#         Nhập mã cần xóa
#         Chuẩn hóa dữ liệu

#         Nếu tồn tại:
#             Xóa khỏi danh sách
#         Ngược lại:
#             Báo không tìm thấy

#     Nếu chọn 4:
#         Thoát chương trình

#     Ngược lại:
#         Báo lựa chọn không hợp lệ


order_list = ["GE001", "GE002", "GE003"]
while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
""")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    match choice:
        case 1:

            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")

                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order = new_order.strip().upper()
            order_list.append(new_order)
            print("Thêm đơn hàng thành công!")
            print(order_list)
        case 3:
            delete_order = input("Nhập mã đơn hàng cần xóa: ")
            delete_order = delete_order.strip().upper()
            if delete_order in order_list:
                order_list.remove(delete_order)
                print("Xóa đơn hàng thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")