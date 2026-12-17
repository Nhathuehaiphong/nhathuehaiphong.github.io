# nhathuehaiphong.github.io
## Trường dữ liệu data.json (quy tắc kho từ 17/12/2026)
- `nd`: ngày nhận tin của căn (cột ngày trong Airtable). Khi cập nhật kho từ Airtable phải ghi trường này; nếu thiếu, web dùng `t` (ngày thêm căn).
- Tin cũ hơn 1 tháng (theo `nd`, hoặc `t`): web gắn nhãn đỏ "Cần xác minh" (chỉ CTV thấy, khách mở link không thấy).
- Căn Sắp trống: chỉ hiện khi ngày trống `nt` trong vòng 15 ngày tới; chưa có `nt` thì gắn "Cần xác minh ngày trống".
- Trang chủ chỉ hiện 6 căn: tối đa 3 căn Giá tốt (`gt`) + căn Mới về; muốn xem hết thì chọn dự án hoặc bộ lọc.
