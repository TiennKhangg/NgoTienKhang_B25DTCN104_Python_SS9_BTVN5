shipment_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    print("==================================================")

    try:
        main_select = int(input("Chọn chức năng (1-4): "))
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        continue

    match main_select:

        case 1:
            if shipment_list:
                print("\nDanh sách đơn hàng hiện tại:")

                for number, item in enumerate(shipment_list, start=1):
                    print(f"{number}. {item}")
            else:
                print("\nDanh sách hiện đang trống.")

        case 2:
            while True:
                print("\n----- CẬP NHẬT ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng")
                print("2. Sửa đơn hàng")
                print("3. Xóa đơn hàng")
                print("4. Quay lại")
                print("-----------------------------")

                try:
                    update_select = int(input("Chọn chức năng: "))
                except ValueError:
                    print("Lựa chọn không hợp lệ!")
                    continue

                match update_select:

                    case 1:
                        order_id = input("Nhập mã đơn hàng: ")
                        order_state = input("Nhập trạng thái: ")

                        final_id = order_id.strip().upper()
                        final_state = order_state.strip().upper()

                        shipment_list.append(f"{final_id} - {final_state}")

                        print("Đã thêm đơn hàng thành công.")

                    case 2:
                        try:
                            edit_pos = int(input("Nhập vị trí cần sửa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue

                        if 1 <= edit_pos <= len(shipment_list):

                            update_id = input("Nhập mã đơn mới: ")
                            update_state = input("Nhập trạng thái mới: ")

                            fixed_id = update_id.strip().upper()
                            fixed_state = update_state.strip().upper()

                            shipment_list[edit_pos - 1] = f"{fixed_id} - {fixed_state}"

                            print("Đã cập nhật đơn hàng.")
                        else:
                            print("Không tìm thấy đơn hàng.")

                    case 3:
                        try:
                            delete_pos = int(input("Nhập vị trí cần xóa: "))
                        except ValueError:
                            print("Vị trí không hợp lệ!")
                            continue

                        if 1 <= delete_pos <= len(shipment_list):

                            deleted_item = shipment_list.pop(delete_pos - 1)

                            print(f"Đã xóa đơn hàng: {deleted_item}")
                        else:
                            print("Không tìm thấy đơn hàng.")

                    case 4:
                        break

                    case _:
                        print("Lựa chọn không hợp lệ!")

        case 3:
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")

            waiting_count = 0
            shipping_count = 0
            finished_count = 0
            cancel_count = 0
            invalid_count = 0

            for item in shipment_list:

                if " - " in item:

                    _, state = item.rsplit(" - ", 1)

                    state = state.strip().upper()

                    if state == "PENDING":
                        waiting_count += 1

                    elif state == "DELIVERING":
                        shipping_count += 1

                    elif state == "COMPLETED":
                        finished_count += 1

                    elif state == "CANCELLED":
                        cancel_count += 1

                    else:
                        invalid_count += 1
                else:
                    invalid_count += 1

            print(f"PENDING: {waiting_count}")
            print(f"DELIVERING: {shipping_count}")
            print(f"COMPLETED: {finished_count}")
            print(f"CANCELLED: {cancel_count}")

            if invalid_count > 0:
                print(f"OTHERS: {invalid_count}")

            print("Tổng số đơn hàng:", len(shipment_list))

        case 4:
            print("\nThoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")