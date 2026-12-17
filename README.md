# nhathuehaiphong.github.io
## Trường dữ liệu data.json (quy tắc kho từ 17/12/2026)
- `nd`: ngày nhận tin của căn (cột ngày trong Airtable). Khi cập nhật kho từ Airtable phải ghi trường này; nếu thiếu, web dùng `t` (ngày thêm căn).
- Nhãn đỏ "Cần xác minh" (chỉ CTV thấy): mốc 1 tháng tính từ NGÀY CĂN TRỐNG, không phải ngày đăng tin. Ngày trống = `nt` (căn sắp trống) hoặc `nd` (ngày báo đang trống), thiếu thì `t`. Ví dụ trống 01/01/2027 thì đến hết 01/02/2027 vẫn bình thường, sau đó mới Cần xác minh.
- Căn Sắp trống: chỉ hiện khi ngày trống `nt` trong vòng 15 ngày tới; chưa có `nt` thì gắn "Cần xác minh ngày trống".
- Trang chủ chỉ hiện 6 căn: tối đa 3 căn Giá tốt (`gt`) + căn Mới về; muốn xem hết thì chọn dự án hoặc bộ lọc.

## Ảnh căn trên web (quy tắc từ 17/12/2026)
- Mọi ảnh lên web dùng **kiểu A "sáng tự nhiên"**. Đẩy ảnh gốc vào `img/` là GitHub tự làm sáng (scripts/lam_sang_anh.py); ảnh đã xử lý ghi trong `img/.da-lam-sang.json` nên không bị làm sáng 2 lần.
- Ảnh có người, bóng người hoặc người phản chiếu: bỏ hẳn, không đưa lên web, không cắt.
