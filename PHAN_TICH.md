# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lộ trình** (`show_route`) | Không nhập thêm (đọc `route: list`) | In các điểm theo định dạng `1. <điểm 1> -> 2. <điểm 2> -> ...` | **Bẫy 5 (Lộ trình rỗng):** In `Lộ trình trống.` (không báo lỗi) |
| **2. Chèn điểm dừng** (`insert_stop`) | `pos: str -> int` (vị trí `1..n+1`), `name: str` (tên điểm dừng) | Chèn vào vị trí `pos`, in `Đã chèn vào vị trí <i> (dịch <k> điểm).` | **Bẫy 1 (Đầu/cuối):** Chèn cuối dịch `0` điểm, chèn đầu dịch `n` điểm. **Bẫy 5 (Nhập sai):** Vị trí không nguyên: `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>`; tên trống hoặc `> 40` ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| **3. Xóa điểm dừng** (`remove_stop`) | `pos: str -> int` (vị trí `1..n`) | Xóa điểm ở `pos`, in `Đã xóa <tên> (dịch <k> điểm).` | **Bẫy 1 (Cuối):** Xóa điểm cuối dịch `0` điểm. **Bẫy 5 (Nhập sai / rỗng):** Vị trí không nguyên: `Lỗi: Vị trí phải là số nguyên`; vị trí ngoài `1..n` hoặc lộ trình rỗng (`n = 0`): `Lỗi: Vị trí phải từ 1 đến <n>` |
| **4.1. Đảo ngược lộ trình** (`reverse_route`) | Chọn menu phụ `"1"` (`str`) | Đảo ngược toàn bộ danh sách tại chỗ, in `Đã đảo ngược (<k> lần đổi chỗ).` | **Bẫy 3 (Biên):** Danh sách rỗng hoặc 1 điểm trả về `0` lần đổi chỗ, giữ nguyên danh sách |
| **4.2. Bắt đầu từ điểm thứ k** (`rotate_route`) | Chọn menu phụ `"2"` (`str`), `k: str -> int` (vị trí `1..n`) | Xoay tại chỗ bằng 3 lần đảo đoạn, in `Đã xoay (<k> lần đổi chỗ).` | **Bẫy 3 (Biên):** `k = 1` giữ nguyên (`0` lần đổi chỗ); `k = n` đưa điểm cuối lên đầu. **Bẫy 4 (Lộ trình dài):** Xoay `200.000` điểm trong `< 2s`. **Bẫy 5 (Nhập sai):** `k` không nguyên: `Lỗi: Vị trí phải là số nguyên`; `k` ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| **Điều hướng menu & Thoát** (`main`) | `choice: str` (`1..5`), `sub_choice: str` (`1..2`) | Chọn `"5"` in `Chúc tài xế giao hàng thuận lợi!` và thoát | **Bẫy 5 (Menu sai):** Menu phụ sai in `Lựa chọn không hợp lệ.`; menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `route = make_route()` để tạo danh sách 5 điểm dừng mẫu ban đầu.
2. **Vòng lặp chính (`while True`):**
   - Gọi `show_menu()` để hiển thị 5 chức năng của hệ thống.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - **Nếu `choice == "1"`:** Gọi `show_route(route)` để in lộ trình hiện tại.
   - **Nếu `choice == "2"`:** Trong khối `try ... except ValueError`, gọi `read_pos("Vị trí chèn: ")`, đọc `name = input("Tên điểm dừng: ")`, gọi `insert_stop(route, pos, name)` (mở rộng 1 ô cuối, dịch ngược từ cuối về `pos - 1`) và in thông báo kèm số điểm dịch.
   - **Nếu `choice == "3"`:** Trong khối `try ... except ValueError`, gọi `read_pos("Vị trí xóa: ")`, gọi `remove_stop(route, pos)` (dịch xuôi từ `pos - 1` lên, gọi `pop()` bỏ ô cuối) và in tên điểm đã xóa cùng số điểm dịch.
   - **Nếu `choice == "4"`:** In menu phụ, đọc `sub_choice`. Nếu `"1"` gọi `reverse_route(route)`; nếu `"2"` đọc `k` qua `read_pos` và gọi `rotate_route(route, k)`; nếu khác `"1"`, `"2"` thì in `Lựa chọn không hợp lệ.`. Mọi `ValueError` đều được bắt để in `Lỗi: <thông báo>`.
   - **Nếu `choice == "5"`:** In `Chúc tài xế giao hàng thuận lợi!` và dừng vòng lặp bằng `break`.
   - **Trường hợp khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

## 3. Số điểm phải dịch

Với lộ trình hiện có $n$ điểm dừng (đánh vị trí từ $1$ đến $n$):

| Thao tác | Vị trí 1 | Giữa (vị trí $p$) | Cuối | Big-O |
|---|---|---|---|---|
| Chèn (vị trí $1 \dots n+1$) | $n$ điểm | $n - p + 1$ điểm | $0$ điểm (tại $n+1$) | $O(n)$ |
| Xóa (vị trí $1 \dots n$) | $n - 1$ điểm | $n - p$ điểm | $0$ điểm (tại $n$) | $O(n)$ |

## 4. Xoay bằng ba lần đảo

Chạy tay `rotate_route(route, 3)` trên 5 điểm mẫu `["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` ($n = 5, k = 3$, điểm bắt đầu mới ở chỉ số `k - 1 = 2`):

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (`0..1`, `1` lần đổi chỗ) | `['Chợ Bến Thành', 'Kho Quận 1', 'Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền']` |
| Đảo đoạn sau (`2..4`, `1` lần đổi chỗ) | `['Chợ Bến Thành', 'Kho Quận 1', 'Thảo Điền', 'Landmark 81', 'Nhà thờ Đức Bà']` |
| Đảo cả list (`0..4`, `2` lần đổi chỗ) | `['Nhà thờ Đức Bà', 'Landmark 81', 'Thảo Điền', 'Kho Quận 1', 'Chợ Bến Thành']` |

**Vì sao ba lần đảo cho đúng kết quả:**
- Chia lộ trình ban đầu thành hai đoạn liên tiếp $A$ (gồm $k - 1$ điểm đầu) và $B$ (gồm $n - k + 1$ điểm còn lại từ vị trí $k$ đến hết), lộ trình có dạng $AB$.
- Lần 1 đảo đoạn $A$ cho ra $A^R B$; lần 2 đảo đoạn $B$ cho ra $A^R B^R$.
- Lần 3 đảo toàn bộ danh sách $(A^R B^R)^R = (B^R)^R (A^R)^R = BA$. Đoạn $B$ được đưa trọn lên đầu và đoạn $A$ chuyển xuống cuối mà vẫn bảo toàn nguyên vẹn thứ tự nội bộ của từng đoạn.

**Số lần đổi chỗ, bộ nhớ phụ:**
- **Số lần đổi chỗ theo $n$:** Với $k = 1$, hàm không cần xoay nên tốn $0$ lần đổi chỗ. Với $1 < k \le n$, tổng số lần đổi chỗ là $\lfloor \frac{k-1}{2} \rfloor + \lfloor \frac{n-k+1}{2} \rfloor + \lfloor \frac{n}{2} \rfloor$ (nằm trong khoảng $n - 1$ đến $n$ lần đổi chỗ), đạt độ phức tạp thời gian tuyến tính **$O(n)$**.
- **Bộ nhớ phụ so với cách cắt lát:** Thuật toán ba lần đảo sửa trực tiếp trên `route` bằng hai biến chỉ số `left`, `right` nên chỉ tốn bộ nhớ phụ **$O(1)$**. Ngược lại, cách cắt lát (`route[k-1:] + route[:k-1]`) phải sao chép và cấp phát các list mới chứa toàn bộ $n$ phần tử, tốn bộ nhớ phụ **$O(n)$**.