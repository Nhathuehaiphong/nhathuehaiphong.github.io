# nhathuehaiphong.github.io
## Trường dữ liệu data.json (quy tắc kho từ 17/12/2026)
- `nd`: ngày nhận tin của căn (cột ngày trong Airtable). Khi cập nhật kho từ Airtable phải ghi trường này; nếu thiếu, web dùng `t` (ngày thêm căn).
- Nhãn đỏ "Cần xác minh" (chỉ CTV thấy): mốc 1 tháng tính từ NGÀY CĂN TRỐNG, không phải ngày đăng tin. Ngày trống = `nt` (căn sắp trống) hoặc `nd` (ngày báo đang trống), thiếu thì `t`. Ví dụ trống 01/01/2027 thì đến hết 01/02/2027 vẫn bình thường, sau đó mới Cần xác minh.
- Căn Sắp trống: chỉ hiện khi ngày trống `nt` trong vòng 15 ngày tới; chưa có `nt` thì gắn "Cần xác minh ngày trống".
- Trang chủ chỉ hiện 6 căn: tối đa 3 căn Giá tốt (`gt`) + căn Mới về; muốn xem hết thì chọn dự án hoặc bộ lọc.

## Ảnh căn trên web (quy tắc từ 20/12/2026, thay quy tắc 17/12)
- Ảnh để NGUYÊN như anh gửi: không làm sáng, không chỉnh màu. GitHub không còn tự làm sáng ảnh (scripts/lam_sang_anh.py chỉ dùng khi anh yêu cầu).
- Giữ TẤT CẢ ảnh anh gửi cho một căn (quy tắc 18/12), không bỏ ảnh, không hỏi lại.

## Mã căn ẩn địa chỉ (thêm 22/12/2026)
- Từ STT 412 trở đi, căn Văn Cao dùng mã `VC-<STT>`, căn Vinhomes Imperia dùng mã `VI-<STT>` (giống `VM-`, `WF-`). Không đổi về số nhà/tên tòa.
- VM-417 và VM-418 dùng chung một bộ ảnh `img/vm-418-*.jpg`.
- Các ảnh sau trong thư mục Drive đã cố ý KHÔNG đưa lên web (có logo, có chữ, trùng ảnh hoặc có người trên TV), không thêm lại: VM-415_06; VM-418_06 đến VM-418_16; VM-425_08; VC-434_05, _06, _07.

## Đã bao điện nước (thêm 22/12/2026)
- `bdn`: true khi giá thuê đã bao điện nước (Ghi chú trong Airtable có "ĐÃ BAO điện nước"). Web hiện dòng này dưới giá và trong tin copy. Khi cập nhật kho phải giữ nguyên trường này; nếu giá đổi sang loại chưa bao thì bỏ đi.
