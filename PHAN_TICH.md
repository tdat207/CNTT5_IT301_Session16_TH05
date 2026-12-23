# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem theo giá | Chọn thuật toán 1–3 (chuỗi) | In sản phẩm theo giá, cùng giá thì mã nhỏ trước, rồi in số phép so sánh. | Chọn sai thì báo phải nhập từ 1 đến 3. Danh sách nhập giữ nguyên. |
| Thêm sản phẩm | Mã, tên, giá (chuỗi) | Thêm vào cuối danh sách và in mã đã chuẩn hóa. | Báo mã sai hoặc trùng, tên rỗng hay giá ngoài khoảng hoặc sai kiểu. |
| Đo thời gian | Chọn 3 (chuỗi) | In thời gian của ba thuật toán với 500, 1000 và 2000 sản phẩm. | Tạo dữ liệu trước khi đo và dùng cùng đầu vào cho cả ba cách. |
| Thoát | Chọn 4 (chuỗi) | In Tạm biệt! | Chọn sai menu chính thì báo phải nhập từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)

Tạo danh sách mẫu rồi hiện menu chính. Chọn 1 thì mở menu phụ để chọn Selection, Bubble hoặc Insertion và xếp trên bản chép. Chọn 2 để thêm, 3 để đo hoặc 4 để thoát. Dữ liệu sai thì báo lỗi rồi hiện lại menu chính.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Viết tắt mã DMX bằng ba số cuối. Ban đầu là 104, 101, 107, 102, 110.

- Selection chọn 101, 102, 107, 104 ở bốn lượt. Số lần so là 4 + 3 + 2 + 1 = 10.
- Bubble sau lượt đầu có 101, 107, 102, 104, 110. Lượt hai đổi 107 với 102. Lượt ba không đổi chỗ nên dừng, tổng 4 + 3 + 2 = 9.
- Insertion chèn lần lượt 101, 107, 102, 110, tốn 1 + 2 + 3 + 1 = 7 lần so. Khi chèn 102, nó dừng sau khi so với 101 vì 101 cùng giá nhưng mã nhỏ hơn.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 4.86 | 7.79 | 3.26 |
| 1000 | 20.36 | 40.15 | 17.58 |
| 2000 | 101.73 | 169.09 | 73.85 |

Phiên bản Python, máy đo: Python 3.14.5, Intel Core Ultra 5 225H.

## 5. Nhận xét

Từ 500 lên 1000, thời gian Selection, Bubble và Insertion tăng lần lượt 4,19, 5,15 và 5,39 lần. Từ 1000 lên 2000, các tỉ lệ là 5,00, 4,21 và 4,20. Số phép so sánh dễ đối chiếu hơn vì với cùng đầu vào, nó giữ nguyên giữa các máy, còn thời gian có thể dao động.
