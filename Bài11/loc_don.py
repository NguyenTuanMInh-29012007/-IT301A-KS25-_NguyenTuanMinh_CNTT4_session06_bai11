"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    removed = 0
    done = 0

    for order in orders:
        if order[1].upper().strip() == "CANCELLED":
            removed += 1
        else:
            orders[done] = order
            done += 1

    orders[done:] = []
    return removed



def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    total = len(orders)

    if k <= 0:
        orders[:] = []
        return total

    if k >= total:
        return 0

    removed = total - k 
    keep = orders[removed:]
    orders[:k] = keep
    del orders[k:]
    return removed


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    removed_order = remove_cancelled(orders)
    keep_order = keep_last(orders, k)

    return (
        f"Đã xóa {removed_order} đơn hủy,"
        f"bỏ {keep_order} đơn cũ, "
        f"còn {len(orders)} đơn."
    )


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
