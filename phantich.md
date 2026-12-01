Lỗi 1: Sử dụng sai toán tử so sánh Trong code AI sử dụng điều kiện buyers.count(b) > min_orders.

Yêu cầu bài toán là khách hàng có số đơn hàng từ min_orders trở lên, vì vậy phải sử dụng >= thay vì >.

Ví dụ Test 1: Khách hàng KH01 có đúng 2 đơn hàng. Điều kiện 2 > 2 trả về False nên AI không đưa KH01 vào kết quả.

Cách sửa: Thay > bằng >=. Lỗi 2: Không chuẩn hóa mã khách hàng Code AI không sử dụng strip() và upper() trước khi đếm số đơn hàng.

Ví dụ Test 3: Các mã "KH03", "kh03 " và "KH03" thực chất là cùng một khách hàng. Tuy nhiên, AI xem chúng là các chuỗi khác nhau nên đếm không chính xác.

Cách sửa: Chuẩn hóa mã khách hàng bằng strip().upper() trước khi xử lý. Lỗi 3: Không sắp xếp kết quả Code AI giữ nguyên thứ tự xuất hiện của khách hàng trong danh sách đầu vào, không sắp xếp theo mã tăng dần.

Ví dụ Test 4: Kết quả AI là ["KH09", "KH02"], trong khi kết quả đúng phải là ["KH02", "KH09"].

Cách sửa: Sử dụng result.sort() trước khi trả về kết quả.