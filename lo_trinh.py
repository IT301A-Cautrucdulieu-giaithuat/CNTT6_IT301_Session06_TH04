"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    total_stops = len(route)
    if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > total_stops + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {total_stops + 1}")

    clean_name = check_name(name)
    target_idx = pos - 1

    # Mở rộng thêm 1 ô ở cuối rồi dịch ngược từ cuối về target_idx để không ghi đè mất dữ liệu
    route.append("")
    moved_count = 0
    for idx in range(total_stops, target_idx, -1):
        route[idx] = route[idx - 1]
        moved_count += 1

    route[target_idx] = clean_name
    return moved_count


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    total_stops = len(route)
    if not isinstance(pos, int) or isinstance(pos, bool) or pos < 1 or pos > total_stops:
        raise ValueError(f"Vị trí phải từ 1 đến {total_stops}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    # Dịch các điểm đứng sau từ trái sang phải để lấp chỗ trống, sau đó bỏ ô thừa cuối cùng
    moved_count = 0
    for idx in range(target_idx, total_stops - 1):
        route[idx] = route[idx + 1]
        moved_count += 1

    route.pop()
    return removed_name, moved_count


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    left = i
    right = j
    swap_count = 0
    while left < right:
        route[left], route[right] = route[right], route[left]
        left += 1
        right -= 1
        swap_count += 1
    return swap_count


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    total_stops = len(route)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > total_stops:
        raise ValueError(f"Vị trí phải từ 1 đến {total_stops}")

    if k == 1 or total_stops <= 1:
        return 0

    # Ba lần đảo đoạn tại chỗ: đoạn đầu [0..k-2], đoạn sau [k-1..n-1], và toàn bộ [0..n-1]
    swaps_first = reverse_range(route, 0, k - 2)
    swaps_second = reverse_range(route, k - 1, total_stops - 1)
    swaps_all = reverse_range(route, 0, total_stops - 1)
    return swaps_first + swaps_second + swaps_all