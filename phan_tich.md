
# Phân tích và thiết kế: Hệ thống thứ tự lên máy bay Vietjet Air

## 1. Mục tiêu

Xây dựng chương trình quản lý thứ tự lên máy bay bằng Python.

Hệ thống cần:
- Quản lý danh sách hành khách.
- Kiểm tra thông tin check-in.
- Sắp xếp thứ tự lên máy bay bằng Insertion Sort.
- Mời hành khách lên máy bay theo số lượng yêu cầu.
- Xây dựng giao diện dòng lệnh CLI.

## 2. Cấu trúc dữ liệu

Mỗi hành khách được biểu diễn bằng một list gồm 3 phần tử:

```python
[ticket, group, seat]
```

Trong đó:
- `ticket`: Mã vé máy bay.
- `group`: Nhóm hành khách.
- `seat`: Số hàng và chữ ghế.

Danh sách hành khách được lưu bằng list:

```python
passengers = [
    ["VJ1001", "Thường", "12C"],
    ["VJ1002", "SkyBoss", "2A"]
]
```

## 3. Quy tắc kiểm tra dữ liệu

### 3.1. Mã vé

Mã vé phải có dạng:
- Bắt đầu bằng `VJ`.
- Theo sau là đúng 4 chữ số.
- Không phân biệt chữ hoa và chữ thường khi nhập.
- Khi lưu phải chuyển thành chữ hoa.

Ví dụ hợp lệ:
- VJ1001
- vj1002

### 3.2. Nhóm hành khách

Có 3 nhóm hợp lệ:
- Hỗ trợ đặc biệt
- SkyBoss
- Thường

Không phân biệt chữ hoa và chữ thường khi nhập.

### 3.3. Ghế ngồi

Ghế gồm:
- Hàng từ 1 đến 40.
- Chữ ghế từ A đến F.

Ví dụ:
- 1A
- 12C
- 31F
- 40B

Khi nhập phải chuyển chữ ghế thành chữ hoa.

### 3.4. Kiểm tra trùng lặp

Không cho phép:
- Hai hành khách có cùng mã vé.
- Hai hành khách ngồi cùng một ghế.

## 4. Phân tích thứ tự lên máy bay

Thứ tự ưu tiên nhóm:

1. Hỗ trợ đặc biệt.
2. SkyBoss.
3. Thường.

Trong cùng một nhóm:
- Hàng ghế lớn hơn được lên trước.
- Nếu cùng hàng thì chữ ghế tăng dần từ A đến F.

Khóa sắp xếp:

```python
(group_rank(group), -row, letter)
```

Giải thích:
- `group_rank(group)`: Ưu tiên nhóm theo thứ tự 0, 1, 2.
- `-row`: Hàng ghế giảm dần.
- `letter`: Chữ ghế tăng dần.

## 5. Thuật toán Insertion Sort

Không sử dụng `sort()` hoặc `sorted()`.

Ý tưởng:
1. Sao chép danh sách hành khách.
2. Duyệt từng hành khách từ vị trí thứ hai.
3. Lấy hành khách hiện tại làm phần tử cần chèn.
4. So sánh khóa sắp xếp với các phần tử đứng trước.
5. Dịch chuyển phần tử lớn hơn sang phải.
6. Chèn hành khách vào vị trí phù hợp.
7. Trả về danh sách mới.

Pseudocode:

```text
Tạo danh sách mới từ danh sách ban đầu

Với mỗi vị trí i từ 1 đến n - 1:
    current = danh sách[i]
    j = i - 1

    Trong khi j >= 0:
        Nếu phần tử trước có khóa nhỏ hơn hoặc bằng current:
            Dừng

        Dịch phần tử trước sang phải
        Giảm j

    Chèn current vào vị trí j + 1

Trả về danh sách mới
```

## 6. Phân tích các hàm

### make_passengers()

Tạo danh sách 6 hành khách mẫu.

### parse_seat(text)

Kiểm tra định dạng ghế và trả về:
- Số hàng.
- Chữ ghế.

Nếu dữ liệu không hợp lệ, phát sinh ValueError.

### group_rank(name)

Xác định thứ tự ưu tiên của nhóm hành khách.

Nếu nhóm không hợp lệ, phát sinh ValueError.

### check_in(passengers, ticket, group, seat)

Thực hiện:
1. Chuẩn hóa mã vé.
2. Kiểm tra định dạng mã vé.
3. Kiểm tra nhóm hành khách.
4. Kiểm tra ghế.
5. Kiểm tra trùng mã vé.
6. Kiểm tra trùng ghế.
7. Thêm hành khách vào danh sách.

Trả về mã vé đã chuẩn hóa.

### boarding_order(passengers)

Sử dụng Insertion Sort để tạo danh sách hành khách theo thứ tự lên máy bay.

Không làm thay đổi danh sách ban đầu.

### board(passengers, k_text)

Thực hiện:
1. Kiểm tra số lượng khách cần mời.
2. Sắp xếp danh sách hành khách.
3. Lấy k hành khách đầu tiên.
4. Xóa các hành khách đã được mời khỏi danh sách chờ.
5. Trả về danh sách mã vé.

## 7. Kết quả sắp xếp mẫu

Danh sách ban đầu:

```text
VJ1001 | Thường | 12C
VJ1002 | SkyBoss | 2A
VJ1003 | Thường | 31F
VJ1004 | Hỗ trợ đặc biệt | 18B
VJ1005 | Thường | 31A
VJ1006 | SkyBoss | 1C
```

Thứ tự lên máy bay:

```text
1. VJ1004 | Hỗ trợ đặc biệt | 18B
2. VJ1002 | SkyBoss | 2A
3. VJ1006 | SkyBoss | 1C
4. VJ1005 | Thường | 31A
5. VJ1003 | Thường | 31F
6. VJ1001 | Thường | 12C
```

## 8. Độ phức tạp thuật toán

Với n là số lượng hành khách:

| Trường hợp | Độ phức tạp |
|---|---|
| Tốt nhất | O(n) |
| Trung bình | O(n²) |
| Xấu nhất | O(n²) |

Bộ nhớ phụ:
- O(n) do tạo bản sao danh sách hành khách.

## 9. Luồng hoạt động CLI

```text
Bắt đầu
   |
Tạo danh sách hành khách
   |
Hiển thị menu
   |
   +-- 1: Xem thứ tự lên máy bay
   |
   +-- 2: Check-in hành khách
   |
   +-- 3: Mời khách lên máy bay
   |
   +-- 4: Thoát chương trình
   |
Quay lại menu nếu chưa thoát
```

## 10. Kết luận

Chương trình sử dụng Insertion Sort để sắp xếp hành khách theo nhóm ưu tiên, hàng ghế giảm dần và chữ ghế tăng dần.

Các chức năng được tách thành những hàm riêng biệt để dễ kiểm tra, bảo trì và mở rộng.
