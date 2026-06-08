available_seats = 50
flight_revenue = 0.0

BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(quantity, ticket_class):
    """
    Tính tổng tiền vé máy bay.

    Args:
        quantity (int): Số lượng vé.
        ticket_class (int): 1 = Economy, 2 = Business.

    Returns:
        float: Tổng tiền sau khi cộng phí dịch vụ.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05

    return subtotal + service_fee


def book_ticket(quantity, total_price):
    global available_seats
    global flight_revenue

    if quantity > available_seats:
        print(
            f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống."
        )
        return False

    available_seats -= quantity
    flight_revenue += total_price

    return True


def cancel_ticket(quantity):
    global available_seats
    global flight_revenue

    if available_seats + quantity > MAX_SEATS:
        print(
            "Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra."
        )
        return None

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount


def print_flight_report():
    """
    In báo cáo tình trạng chuyến bay.

    Báo cáo gồm:
    - Sức chứa tối đa
    - Ghế đã đặt
    - Ghế trống
    - Tổng doanh thu hiện tại
    """
    booked_seats = MAX_SEATS - available_seats

    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Dữ liệu phải lớn hơn 0.")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ.")


def get_ticket_class():
    while True:
        ticket_class = input(
            "Chọn hạng vé (1: Economy, 2: Business): "
        )

        if ticket_class in ["1", "2"]:
            return int(ticket_class)

        print("Hạng vé không hợp lệ.")


def main():
    while True:
        print("""
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
""")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                print("\n--- ĐẶT VÉ MÁY BAY ---")

                quantity = get_positive_integer(
                    "Nhập số lượng vé: "
                )

                ticket_class = get_ticket_class()

                if quantity > available_seats:
                    print(
                        f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống."
                    )
                    continue

                if ticket_class == 1:
                    class_name = "Economy"
                    ticket_price = BASE_PRICE
                else:
                    class_name = "Business"
                    ticket_price = BASE_PRICE * 1.5

                subtotal = quantity * ticket_price
                service_fee = subtotal * 0.05
                total_price = calculate_ticket_cost(
                    quantity,
                    ticket_class
                )

                if book_ticket(quantity, total_price):
                    print("-> Xác nhận đặt chỗ:")
                    print(
                        f"Số lượng: {quantity} | Hạng: {class_name}"
                    )
                    print(f"Tạm tính: ${subtotal}")
                    print(
                        f"Phí dịch vụ (5%): ${service_fee}"
                    )
                    print(
                        f"Tổng thanh toán: ${total_price}"
                    )
                    print(
                        f"Đặt vé thành công! Ghế trống còn lại: {available_seats}"
                    )

            case "2":
                print("\n--- HỦY VÉ & HOÀN TIỀN ---")

                quantity = get_positive_integer(
                    "Nhập số lượng vé muốn hủy: "
                )

                refund_amount = cancel_ticket(quantity)

                if refund_amount is not None:
                    print(
                        f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount} (80% giá cơ bản)."
                    )
                    print(
                        f"Ghế trống hiện tại: {available_seats}"
                    )

            case "3":
                print_flight_report()

            case "4":
                print(
                    "Đóng hệ thống. Kết thúc phiên làm việc."
                )
                break

            case _:
                print("Lựa chọn không hợp lệ.")


main()