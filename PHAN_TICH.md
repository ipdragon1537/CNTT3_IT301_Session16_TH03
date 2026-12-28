# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ------------------ | ----------------------- | ------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Menu chính | str | Chuyển sang chức năng tương ứng, chọn 4 thì báo tạm biệt và thoát | Nhập ngoài mấy cái lụa chọn, nhập sai |
| Xem suất chiếu | str | In danh sách bản sao đã xếp r , mỗi dòng in theo đúng cột tương ứng | Nhập sai, với trường hợp sắp xếp r thì khi chạy thì lệch 1 cặp kề nhau |
| Thêm suất chiếu | str | thêm [mã,tên phim,thời gian,suất ghế] vào cuối danh sách và in thông báo thêm thành công | Mã trống, nhập sai, nhập trống thì in ra thông báo tương ứng |
| Đặt vé | str | Trừ số ghế của suất tương ứng và in ra thông báo đặt ghế thành công | nhập mã ko tồn tại, nhập sai, đặt quá số ghế còn lại , suất hết vé |
| Thoát | str | In ra thông báo tạm biệt và thoát chương trình | Ko có |

## 2. Luồng chương trình (cả menu phụ)

Khởi tạo danh sách suất chiếu mẫu

Gọi show_menu() để in menu chính

đọc lựa chọn choice

Nếu:

+Chọn 1: In menu phụ (xem theo giờ chiếu hoặc theo ghế)

```
  +Nếu chọn xem theo giờ chiếu thì in danh sách phim theo thời gian tăng dần
  +Nếu chọn xem theo ghế trống thì in danh sách phim theo số ghế giảm dần (từ nhiều ghế nhất cho đến khi không còn ghế nào nx)
```

+Chọn 2:Nhập mã phim, tên phim, thời gian, số ghế , kiểm tra tính hợp lệ của từng cái nhập vào, nhập hợp lệ r thì thêm vào cuối danh sách r in ra thông báo thêm thành công

+Chọn 3:Nhập mã vé, số ghế, kiểm tra tính hợp lệ của cái nhập vào , kiểm tra hợp lệ r thì in ra thông báo đặt ghế thành công và trừ số ghế

+Chọn 4: in ra thông báo thoát và thoát chương trình

## 3. Hàm so sánh cho hai cách xếp

Dữ liệu ban đầu: [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]

Tạo 1 hàm tên là dung_truoc(a,b,mode) trả về True nếu suất a đứng trước suất b:

-Cách 1: Theo giờ chiếu

Ưu tiên giờ chiếu nhỏ hơn thì đứng trước ( tức là giờ chiếu tăng dần) ; nếu cùng giờ thì so sánh số mã (nhỏ hơn thì đứng trước)

-Cách 2: Theo số ghế

Ưu tiên số ghế nhiều nhất (từ còn nhiều ghế đến khi hết ghế), số ghế trống còn nhiều thì xếp theo số mã

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

* Tạo bản sao danh sách `arr = [row[:] for row in shows]` (hoặc `shows[:]`) để **không sửa lịch gốc**.
* Gọi `n = len(arr)`. Nếu `n == 0`, trả về `([], 0)` (nếu `n == 1`, chạy 1 lượt không đổi chỗ hoặc xử lý theo quy ước — với `n >= 2` chạy vòng lặp bên dưới; chú ý `kiem_tra.py` kiểm tra `sort_shows([], "ghe") == ([], 0)`).
* Khởi tạo `luot = 0`.
* Lặp `i` từ `0` đến `n - 2` (tối đa `n - 1` lượt, hoặc `n == 1` thì xử lý riêng 1 lượt):
  * Đặt cờ `da_doi = False`.
  * Tăng `luot += 1`.
  * Lặp `j` từ `0` đến `n - 2 - i`:
    * Nếu `dung_truoc(arr[j + 1], arr[j], mode)`:
      * Hoán đổi `arr[j], arr[j + 1] = arr[j + 1], arr[j]`.
      * Gán `da_doi = True`.
  * Nếu `not da_doi`: `break` (dừng sớm vì danh sách đã có thứ tự).
* Trả về `(arr, luot)`.
