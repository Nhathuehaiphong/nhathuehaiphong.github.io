# nhathuehaiphong.github.io
## Trường dữ liệu data.json (quy tắc kho từ 17/12/2026)
- `nd`: ngày nhận tin của căn (cột ngày trong Airtable). Khi cập nhật kho từ Airtable phải ghi trường này; nếu thiếu, web dùng `t` (ngày thêm căn).
- Nhãn đỏ "Cần xác minh" (chỉ CTV thấy): mốc 1 tháng tính từ NGÀY CĂN TRỐNG, không phải ngày đăng tin. Ngày trống = `nt` (căn sắp trống) hoặc `nd` (ngày báo đang trống), thiếu thì `t`. Ví dụ trống 01/01/2027 thì đến hết 01/02/2027 vẫn bình thường, sau đó mới Cần xác minh.
- `cxm`: true = anh yêu cầu gắn nhãn "Cần xác minh" ngay, không chờ đủ 1 tháng (thêm 25/12/2026). Căn có `cxm` vẫn giữ trên web dù Airtable ghi "Chưa xác nhận"; chỉ bỏ `cxm` khi chủ xác nhận còn trống.
- Căn Sắp trống: chỉ hiện khi ngày trống `nt` trong vòng 15 ngày tới; chưa có `nt` thì gắn "Cần xác minh ngày trống".
- Chia trang (anh yêu cầu tối 25/12/2026): danh sách hiện HẾT mọi căn, 24 căn một trang (`MOI_TRANG`), nút trang 1, 2, 3… ở cuối. Đổi lọc hoặc sắp xếp thì về trang 1. Kiểu xem Theo dự án (lay-group) không chia trang.
- Ô Sắp xếp: chỉ kiểu Nổi bật giữ 3 căn Giá tốt ở đầu trang 1. Hàng mới về (ngày `nd`/`t` mới nhất trước), Giá tăng, Giá giảm, Theo dự án xếp đúng thứ tự đã chọn, không ghim căn Giá tốt. Căn chưa có giá xuống sau khi xếp theo giá, căn Full luôn xếp cuối.
- Trang chủ khi để Nổi bật: 3 căn Giá tốt (`gt`) ở TRÊN, rồi 6 căn Mới về (không tính trùng căn Giá tốt), rồi tới các căn còn lại. Mới về xếp theo ngày muộn hơn giữa `nd` và `t`, chỉ lấy căn có ảnh, không Full, không Cần xác minh. Căn mới hoặc có tin mới PHẢI ghi `nd` = ngày nhận tin.

## Ảnh căn trên web (quy tắc từ 20/12/2026, thay quy tắc 17/12)
- Ảnh để NGUYÊN như anh gửi: không làm sáng, không chỉnh màu. GitHub không còn tự làm sáng ảnh (scripts/lam_sang_anh.py chỉ dùng khi anh yêu cầu).
- Giữ TẤT CẢ ảnh anh gửi cho một căn (quy tắc 18/12), không bỏ ảnh, không hỏi lại.

## Mã căn ẩn địa chỉ (thêm 22/12/2026)
- Từ STT 412 trở đi, căn Văn Cao dùng mã `VC-<STT>`, căn Vinhomes Imperia dùng mã `VI-<STT>` (giống `VM-`, `WF-`). Không đổi về số nhà/tên tòa.
- VM-417 và VM-418 dùng chung một bộ ảnh `img/vm-418-*.jpg`.
- Các ảnh sau trong thư mục Drive đã cố ý KHÔNG đưa lên web (có logo, có chữ, trùng ảnh hoặc có người trên TV), không thêm lại: VM-415_06; VM-418_06 đến VM-418_16; VM-425_08; VC-434_05, _06, _07.

## Đã bao điện nước (thêm 22/12/2026)
- `bdn`: true khi giá thuê đã bao điện nước (Ghi chú trong Airtable có "ĐÃ BAO điện nước"). Web hiện dòng này dưới giá và trong tin copy. Khi cập nhật kho phải giữ nguyên trường này; nếu giá đổi sang loại chưa bao thì bỏ đi.

## Tiền điện, nước (thêm 25/12/2026)
- `dn`: tiền điện, nước, phí dịch vụ CHƯA gồm trong giá thuê. `e` đồng/số điện; `w` tiền nước, `wu`: `p` phòng, `n` người, `t` tháng (`w` = 0 là miễn phí nước); `s` phí dịch vụ, `su` như `wu`. Ví dụ `{"e":4000,"w":200000,"wu":"p"}`.
- Web hiện ở trang chi tiết, dưới giá, và trong tin copy (đủ 5 ngôn ngữ). Căn chưa rõ thì không có trường này, không đoán. Căn có `bdn` thì không dùng `dn`.
- Lấy từ Ghi chú trong Airtable; khi cập nhật kho phải giữ nguyên trường này.

## Nhóm căn thêm 22/12/2026 (Sentosa, Minato, Lakeside, 2824 Lotus)
- Sentosa 1901 và 12A01 dùng chung `img/sentosa-1901-*`, mỗi căn 12 ảnh, thứ tự khác nhau (anh chốt 25/12/2026).
- Chung một bộ ảnh: Sentosa 2317, 2415, 2416, 2423 dùng `img/sentosa-2317-*`; Minato 22B14 và 1714 CT1 dùng `img/minato-22b14-ct1-*`; Minato 1715 và 1716 CT1 dùng `img/minato-1715-ct1-*`.
- Ảnh trong Drive cố ý KHÔNG đưa lên web (có người, bóng người, hoặc lộ biển số cửa), không thêm lại (số cuối tên file): 2317/2415/2416/2423: 12, 13; 912B: 19; 2824 Lotus: 05, 08; 22B12A: 12, 13; 1715/1716: 09; Lakeside B1110 (25/12 từng đổi thành A1110 dual key, 31/12/2026 anh bảo sửa lại B1110, 2 ngủ 69 m² theo mặt bằng; file ảnh trên web vẫn tên `lakeside-a1110-*`): 01; Lakeside B1503: `410_LakesideB1503_09 (1).jpg` và `410_LakesideB1503_15.jpg`; các file `_08 (1)`, `_11 (1)`, `_12`, `_13` đã có trên web.

## Căn Full trên web (anh chốt 22/12/2026, thay kiểu làm mờ 21/12)
- Khung thẻ y hệt căn trống: ảnh rõ nét, không mờ, không gắn chữ hay nhãn lên ảnh; giá giữ nguyên cỡ và màu, không gạch.
- Dòng ngang đỏ "ĐÃ CHO THUÊ" nằm đúng ô hai nút Copy tin / Lưu ảnh. Góc trên phải ghi "Full" chữ đỏ.
- Tự áp dụng khi `s` = "Full" trong data.json, không phải chỉnh tay từng căn. Lịch cập nhật hằng ngày không đổi kiểu này.

## Cách ghi giá thuê và diện tích (anh chốt 22/12/2026)
- Giá thuê luôn dùng dấu chấm: 6.5 triệu/tháng, không ghi 6,5. Áp dụng cho web, tin copy, ảnh xem trước link. Diện tích cũng dùng dấu chấm: 70.8 m².

## Mục Homestay (thêm 22/12/2026)
- Trang `/homestay/`, dữ liệu `homestay/data.json`. Mỗi bên cho thuê là một mục trong `ben` với bảng giá, quy định (`qd`) và lịch riêng. Giá tính bằng nghìn đồng.
- Quy định phải hiện trên từng căn và trong tin copy (anh yêu cầu). Căn có yêu cầu riêng thì ghi thêm vào `qd` của căn đó; giá riêng ghi vào `gia`; ảnh ghi vào `im`.
- Trang công khai: KHÔNG ghi tên khách, tên bên cho thuê, SĐT chủ, hoa hồng.
- Cập nhật lịch bên MP: `python3 -I scripts/homestay_mp.py lich.xlsx homestay/data.json`. Số MP-01 đến MP-17 trùng số thứ tự trong lịch tháng 12/2026 của bên đó.

## Giá dài hạn / ngắn hạn (thêm 22/12/2026)
- `g` là giá dài hạn, `gn` là giá ngắn hạn, cùng đơn vị triệu/tháng (Airtable: cột "Giá ngắn hạn"). Có `gn` nghĩa là chủ nhà nhận khách ngắn hạn; để trống thì không ghi trường này.
- Mục Ngắn hạn hiện TẤT CẢ căn có `gn`, kể cả căn Full (xếp cuối, thanh ĐÃ CHO THUÊ), anh yêu cầu 23/12/2026. Không chia theo số tháng (anh chốt).
- Danh sách dự án homestay ở `duan` trong `homestay/data.json`; dự án chưa có căn tự hiện mờ "sắp có".
- Ảnh homestay bên MP: `img/hs-mp-<số>-<n>.jpg`, lấy từ album nhóm Zalo ngày 22/12/2026. MP-12 đã cố ý bỏ 6 ảnh (có người soi gương/bóng người, ảnh ghép), không thêm lại. MP-02, 05, 08, 10, 18, 19 chưa có ảnh.
- Khách tự bấm giờ nhận và giờ trả (22/12/2026, thay kiểu Theo đêm / Theo giờ). Tới 6 tiếng tính theo giờ (tối thiểu 3 tiếng); lâu hơn tính theo đêm, cộng giờ nhận sớm / trả muộn; sớm hoặc muộn quá 6 tiếng tính thêm 1 ngày.
- Trên thẻ căn KHÔNG hiện lịch 14 đêm, ngày kín hay danh sách căn kín (anh bỏ 22/12/2026): chỉ hiện căn hợp với giờ khách chọn.
- Lịch chọn ngày và ô dự án KHÔNG ghi số căn (anh bỏ 22/12/2026). Bố cục: trên là "Chọn theo nhu cầu", dưới là "Các lựa chọn phù hợp".

## Homestay gọn lại (28/12/2026, khách báo khó dùng, khó kiểm tra)
- Lịch ĐÓNG sẵn, bấm Check-in / Check-out mới mở; có nút Tối nay, Ngày mai, Thứ 7. Có hàng lọc Tất cả / Còn trống / Hỏi lại lịch / Đã cho thuê kèm số căn; căn chắc chắn trống lên trước căn "Hỏi lại lịch".
- Hiện 12 căn một lần, nút "Xem thêm". Vẫn đủ hết các căn. Kéo xuống có thanh nhỏ ghi ngày giờ và nút Đổi ngày.
- Thẻ chỉ để giá, loại căn, diện tích, lưu ý; phần tính tiền từng dòng và tiêu chuẩn khách xem ở trang chi tiết. Tiền thêm người thì vẫn ghi trên thẻ. CSS mới nằm ở khối `<style id="moi">` trong `homestay/index.html`.

## Homestay bên LX (thêm 23/12/2026)
- Mục `lx` trong `homestay/data.json`: 32 căn mã VM-/VC-/VI- (412–443), cũng cho thuê tháng ở trang chủ, dùng chung ảnh với trang chủ. Dự án của từng căn ghi ở `duan` của căn.
- `gia.g` = [ngày thường, thứ 6, thứ 7, lễ], nghìn đồng; `null` = bên cho thuê chưa báo giá lễ, trang tạm tính giá cuối tuần và ghi cần xác nhận. `khonggio`: không có giá theo giờ, nên khách chọn tới 6 tiếng thì không hiện. `khonglich`: bên này chỉ báo còn/hết phòng, không có lịch theo ngày.
- Airtable: cột "Giá homestay ngày thường" và "Giá homestay cuối tuần" (nghìn/đêm). Căn chuyển Full thì bỏ khỏi `lx`.
- Bấm vào căn mở trang chi tiết (`/homestay/#mp-07`): ảnh lớn, tổng tiền, thông tin căn, bảng giá, quy định, copy link. Quy định nằm ở trang chi tiết và trong tin copy, thẻ căn chỉ để thông tin chính (23/12/2026).
- Tiêu chuẩn khách và tiền thêm người gắn vào TỪNG CĂN, vì mỗi chủ nhà một kiểu (anh chốt 23/12/2026); không làm bảng chung. Căn khác quy định chung của chủ thì ghi `gia.nl`, `gia.te` và `them` {nl, tre} vào chính căn đó.
- Hai ô Check-in (xanh đậm) và Check-out (vàng đậm) đặt CẠNH NHAU, to và nổi bật như nhau; lịch và giờ nằm chung bên dưới, đổi màu theo ô đang chọn (anh yêu cầu 23/12/2026).
- Ảnh homestay Mopius lấy từ 2 nhóm Zalo: "CTV Mopius Apartment - HHCM" và "Nhà Thuê HP - Mopius" (tên căn nằm NGAY DƯỚI bộ ảnh). MP-05, MP-10 lấy 23/12/2026; MP-05 bỏ 2 ảnh có người trong gương. Còn thiếu ảnh: MP-02, 08, 18, 19.
- Mục số khách (người lớn, trẻ em) đặt ĐẦU TIÊN trong form homestay. Căn chưa có tiêu chuẩn / mức thêm người thì tạm tính phụ thu 0đ; căn nào có `nl` + `them` thì tự cộng (anh chốt 23/12/2026).
- Đưa HẾT các căn lên web (anh chốt 23/12/2026, thay kiểu ẩn): căn trống lên trước, căn không hợp số khách/giờ kế tiếp, căn đã có khách đúng giờ đang chọn xếp cuối, ghi Full đỏ và thanh ĐÃ CHO THUÊ như trang thuê tháng. Ngoài khoảng lịch của chủ nhà thì ghi "Hỏi lại lịch".
- `full:1` ở căn bên LX = bảng của họ ghi HẾT PHÒNG. Mã LX-01…16 là căn đang hết. Ảnh `img/hs-lx-<số>-<n>.jpg` lấy từ link thư mục trong bảng của họ (LX-04 dùng chung ảnh LX-03; LX-06, LX-16 họ chưa có link ảnh). Đã bỏ 9 ảnh lộ logo/tên bên cho thuê hoặc biển số xe, không thêm lại.

## Homestay bên LA (thêm 23/12/2026)
- Mục `la` trong `homestay/data.json`: 17 căn LA-01…LA-17 (Hoàng Huy Grand, DOJI, Sentosa), ảnh `img/hs-la-<số>-<n>.jpg`. Lịch cập nhật bằng `scripts/homestay_la.py` (chỉ đổi giờ kín, giữ nguyên giá và ảnh).
- `gia.g2`: giá đêm khi tối đa 2 khách, mở 1 phòng ngủ. `gia.hw`: giá giờ thứ 6, thứ 7. `gia.gs`: giờ nhận sớm / trả muộn [2 khách, đông hơn]. `gia.mx`: tổng khách tối đa, quá thì ẩn căn.
- Không thêm lại ảnh có biển ghi tên bên cho thuê (LA-01).
- LA-18 chưa có giá và ảnh từ bên cho thuê (23/12/2026): đang dùng giá của LA-09, ghi chú ở `luu` của căn. Có giá thật thì sửa `gia` và xóa `luu`.
- Trường thông tin thêm của từng căn: `dc` địa chỉ, `gan` gần đâu, `tn` danh sách tiện nghi (hiện ở trang chi tiết và tin copy).
- Trang Homestay dùng CÙNG KIỂU với trang Căn hộ thuê tháng (đầu trang, thẻ căn, cỡ chữ, lưới 3 cột trên máy tính). Sửa kiểu ở một trang thì sửa cả trang kia (anh yêu cầu 23/12/2026).
- Tên dự án ghi GIỐNG NHAU ở cả hai trang. DOJI luôn hiện là "Diamond Crown". Dự án một tòa thì tiêu đề chỉ ghi "Tầng 18", không lặp tên dự án.
- Homestay có ô "Sắp xếp": Giá tăng dần (mặc định), Giá giảm dần, tính theo tổng tiền khách chọn.
- Điện thoại: 1 căn 1 hàng (đã thử 2 căn một hàng ngày 23/12/2026, anh chê nhỏ, không làm lại). Máy tính: 3 căn một hàng, các dòng thẳng nhau bằng CSS subgrid.
- KHÔNG hiện câu "Chưa có lịch trống theo ngày…" và "Đêm lễ đang tạm tính…" trên thẻ và trang chi tiết (anh bỏ 23/12/2026). Căn chưa có lịch chỉ ghi trạng thái "Hỏi lại lịch"; tin copy có 1 dòng xác nhận lại.

## Diện tích tra theo mặt bằng (23/12/2026)
- Căn thiếu diện tích thì TỰ TRA mặt bằng tầng của dự án theo số căn rồi điền (anh yêu cầu), điền cả Airtable. Dùng diện tích thông thủy.
- Sentosa căn 01 = 102.7 m², 3 ngủ 2 WC; căn 07 = 73.8 m², 2 ngủ 2 WC (tầng 7-24). HHCM Camellia căn 21 = 70.1 m², 2 WC. HH Grand căn 10, 23 = 54.7 m², 2 WC.
- Hoàng Huy Commerce (3 tòa): hoanghuy-commerce.vn/san-pham. Hoàng Huy Grand: duandatcang.com (ảnh CHxx). Sentosa: sentosasky.com (mặt bằng 7-24, tầng 5 riêng). Diamond Crown: diamondcrownhaiphong.com/du-an (trang này ghi ngược nhãn thông thủy / tim tường, lấy số nhỏ). Minato: chungcuminatohaiphong.com.
- Căn dual-key Sentosa (số 21, cả căn 66 m²) theo bản vẽ DK1: phần A 39.3 m² (khách bếp 16.5, ngủ 10, phòng nhỏ 5.5, WC 3.7, lô gia và giặt 3.6), phần B 20 m² (ngủ 16.3, WC 3.7).

## Nguồn thuê tháng bên MP (thêm 23/12/2026)
- Lấy từ nhóm Zalo "CTV Mopius Apartment - HHCM", bảng hàng thuê tháng mới nhất 21/12/2026. Airtable STT 464 đến 474; chữ cuối mã căn bên đó: A = Lotus, B = Camellia, C = Tulip.
- Thuê lẻ 1 tháng cộng 1 triệu so với giá dài hạn (nhóm báo 10/12). Căn Full vẫn ghi `nt` là ngày trống lại.
- Căn chưa có giá tháng (716, 2905 Tulip, 12A05 Lotus) và căn chưa chắc còn nhận thuê tháng (2005 Lotus) chỉ để trong Airtable, chưa lên web thuê tháng.
- `tho`: true = căn thô, chưa nội thất, chưa bao phí, thuê từ 6 tháng (2408 Lotus). Hiện dưới giá và trong tin copy. Khi cập nhật kho phải giữ trường này.
- `tho`: "bp" = có sẵn 3 điều hòa, rèm, tủ bếp, chưa có đồ rời nhưng giá ĐÃ bao phí (2212A Tulip, 25/12/2026). Phải giữ trường này.
- Ảnh các căn Full dùng chung file `img/hs-mp-*` với trang Homestay.

## Trang tự lấy bản mới (23/12/2026)
- Đoạn script đầu `<head>` của `index.html` và `homestay/index.html` so ngày trang đang mở với ngày trên máy chủ; trang cũ thì tự mở lại kèm `?v=` rồi xóa `?v=` khỏi địa chỉ. Giữ đoạn này khi sửa trang, vì trình duyệt trong Zalo giữ trang cũ lâu.

## Ngày trống lại của căn Full (anh yêu cầu 23/12/2026)
- Thuê tháng: `nt` của căn Full hiện ở góc trên phải thẻ căn, NGAY DƯỚI chữ "Full": "Trống từ 21/01/2027". Thanh đỏ chỉ một dòng "ĐÃ CHO THUÊ", không thêm gì (anh chốt 23/12/2026). Lấy từ cột "Ngày trống" trong Airtable. Chỉ biết tháng thì ghi `YYYY-MM` (Airtable để trống cột ngày, tháng nằm ở Ghi chú). Cập nhật kho phải GIỮ `nt`; không biết ngày thì bỏ trống, không đoán.
- Homestay: cùng kiểu, "Trống từ dd/mm/yyyy" tự tính từ lịch chủ nhà theo số giờ khách chọn. Bên chỉ báo còn/hết phòng (LX) thì không có ngày.

## Homestay bên LG (thêm 23/12/2026)
- Mục `lg` trong `homestay/data.json`: 10 căn LG-01…LG-10, đều ở Diamond Crown, ảnh `img/hs-lg-<số>-<n>.jpg`. Lịch cập nhật bằng `python3 -I scripts/homestay_lg.py lich.xlsx homestay/data.json` (chỉ đổi giờ kín, giữ nguyên giá và ảnh). Mã căn ứng với số phòng ghi trong Airtable (STT 479).
- Giá thứ 6 bằng ngày thường, chỉ thứ 7 và lễ giá cao. Căn 3 ngủ không có giá theo giờ (không ghi `h` trong bảng giá): trang tự báo "Không thuê theo giờ".
- Studio LG-01: 2 người lớn, 1 trẻ, tối đa 3 khách, theo studio bên LA (anh chốt 23/12/2026).
- Chưa có từ chủ nhà: tiền thêm người, phí trả muộn căn 3 ngủ. Chưa có ảnh: LG-08, 09, 10.
- LG-05 cũng cho thuê tháng ở trang chủ, dùng chung ảnh. KHÔNG ghi hoa hồng lên web.

## Căn chưa đủ thông tin từ chủ nhà (anh chốt 23/12/2026)
- Chưa có tiền thêm người hoặc tiêu chuẩn khách thì ghi "hỏi lại chủ nhà", không ghi "tạm không tính". Có số thật thì điền `nl`, `te`, `them`.
- Bên LG: giá Tết giữ đúng bảng của chủ nhà (3 ngủ 2 triệu). Bên LX và LA: giá lễ BẰNG giá cuối tuần (anh chốt, không hỏi lại nữa).
- Bên LX báo 23/12: 1 ngủ 2 người lớn, 2 ngủ 4 người lớn; studio tính như 1 ngủ (anh chốt 23/12). Bên LX chỉ bán theo đêm, không bán giờ; số trẻ em mỗi căn 1 bé, lấy theo mức chung của các bên khác (anh chốt 23/12). Còn thiếu: tiền thêm người, phí nhận sớm / trả muộn.
- Bên LG: số trẻ em theo bên LA (studio và 2 ngủ 1 bé, 3 ngủ 2 bé); nhận phòng 14h (anh chốt 23/12). Chủ nhà từng báo 2 ngủ 2 bé, 3 ngủ 3 bé.

## Phụ phí bên LX và LG (chủ nhà báo 23/12/2026)
- LX: thêm người 100k/người/đêm; nhận sớm / trả muộn studio và 1 ngủ 50k/giờ, 2 ngủ 80k/giờ (`gia.gs`); nhận trước 9h hoặc trả sau 18h tính 1 đêm (`som`: 5, `muon`: 6 giờ).
- LG: thêm người 100k/người/đêm, trẻ em tính dưới 12 tuổi (`te12`). Trả muộn tính theo giờ, không nhảy thành 1 ngày sau 6 tiếng (chủ nhà từng tính 8 tiếng = 560k). Căn 3 ngủ chưa có phí trả muộn.
- LG-08 đã có 3 ảnh. LG-09, LG-10 đang có khách thuê tháng, chưa có ảnh.
- LG-07: 24 ảnh (10 ảnh sau anh gửi 23/12). Ảnh 20 và 22 đã cắt mép phải vì có người trong gương, không thay lại bằng ảnh gốc.
- LA-14: 15 ảnh (thêm 4 ảnh anh gửi 23/12). Ảnh phối cảnh 3D sofa xanh thảm chấm đen không đưa lên. Ảnh tủ mây góc là của LA-15. LA-12 (tầng 5) không dùng ảnh LA-14.
- Trước khi đưa căn từ kho lên web phải đọc Ghi chú: dòng có chữ "KHÔNG đưa" hoặc "TRÙNG" thì bỏ qua, dù Tình trạng là Trống. Sentosa "Mã 24" (STT 394) chính là căn 1124 (STT 382), đã gỡ 23/12, không thêm lại.

## Hướng ban công tra theo mặt bằng (24/12/2026)
- Trường `h` là HƯỚNG BAN CÔNG (Airtable: cột "Hướng"). Căn thiếu hướng thì TỰ TRA bằng `scripts/huong_ban_cong.py` rồi điền cả web và Airtable (anh yêu cầu). Mã căn không đủ rõ thì để trống, không đoán.
- Bảng tra có: Hoàng Huy Commerce, Sentosa, Minato, Lakeside, Hoàng Huy Grand, Diamond Crown. Nguồn từng dự án ghi trong script. Riêng Diamond Crown: mặt bằng không có la bàn, hướng suy từ tin bán, nên hỏi lại chủ nhà khi khách kỹ hướng.
- Vinhomes Marina, Water Front, Văn Cao, Vinhomes Imperia, Làng Việt Kiều là nhà liền kề, mỗi nhà một hướng: không có bảng tra, phải hỏi chủ nhà.

## Ảnh không đưa lên web, đợt 25/12/2026
- Có người, trùng ảnh hoặc lộ biển số cửa, không thêm lại (số cuối tên file trong Drive): 3520 Tulip: 01, 04, 05, 07; 509 Lotus: 03; 1204 Tulip: 04; 2212A Tulip: 02; VI-500: 01, 04, 06, 12; Lakeside A0907: 02, 1703 CML: 06 (bóng người trên kính); Minato 1801 CT1: 04, 07, 09, 16 (bóng người phản chiếu); 3021 CML: 06 (ảnh ghép trùng), 07 (có người). Ảnh 3520 Tulip 06 đến 12 đã cắt viền đen của ảnh chụp màn hình.
- 2901 Tulip: 02 trên web đã cắt mép trái (có người trong gương), không thay bằng ảnh gốc.
- VM-038: ảnh 04 trên web đã cắt bên trái (bóng người trên tủ lạnh), không thay bằng ảnh gốc.
- Lê Hồng Phong Tầng 4 (510): ảnh 01, 02 trên web đã cắt mép (biển số phòng), không thay bằng ảnh gốc.
- WF-029 (30/12/2026): ảnh 03 trên web đã cắt mép trái (vệt trắng của ảnh chụp màn hình), không thay bằng ảnh gốc.
- WF-511: ảnh trên web đã cắt viền đen, ảnh 03 cắt thêm mép phải.
- VM-512: ảnh Drive 03, 04, 05 có người, trên web dùng bản đã cắt (ảnh 03 tách thành 2 ảnh); không thay bằng ảnh gốc.
- VM-481: 09 (người trong gương), 10 (soi ra phòng khác), 11 (gần trùng 06).
- 3226 CML: anh yêu cầu làm sáng ảnh (lam_sang_anh.py; bản đầu quá sáng, anh bảo giảm 20%); ảnh trên web là bản sáng, Drive giữ bản gốc, không thay lại. Ảnh b5 đến b11 anh gửi 26/12, làm sáng nhẹ (trộn 60% kiểu A).
- 2618 CML: 02, 03 (bóng người phản chiếu), 05 (gần trùng 06). Các ảnh còn lại có chữ HOME68 Design ở góc, giữ nguyên bản gốc.
- Sentosa 2007: chọn 12 trong 35 ảnh gốc, bỏ ảnh có người/bóng người và ảnh gần trùng, không cần thêm lại.

## Dự án KHÔNG đưa lên web (anh chốt 25/12/2026)
- 39 LKT (39 Lương Khánh Thiện), 384 LTT (384 Lê Thánh Tông) và mọi căn nhà ở xã hội: không đưa lên web, kể cả khi đang trống. Airtable vẫn lưu như thường. Lịch cập nhật hằng ngày cũng phải bỏ qua các căn này.

## Chưa gồm phí quản lý, internet (thêm 27/12/2026)
- `cbp`: true khi giá thuê CHƯA gồm phí quản lý và internet. Web hiện dòng này dưới giá và trong tin copy (đủ 5 ngôn ngữ). Khi cập nhật kho phải giữ nguyên trường này; chủ báo giá đã bao phí thì bỏ.
- 2108 Lotus: chủ chưa báo ngày trống nên gắn `cxm`, chưa có ảnh. Có ngày trống thì bỏ `cxm`.
- Sentosa 1508: ảnh Drive 04 có người trong gương, không đưa lên web; ảnh 03 trên web đã cắt mép trái (bóng người trong gương), không thay bằng ảnh gốc.
- 3021 CML: anh gửi 8 ảnh mới 28/12/2026, làm sáng 10% (bản 20% anh chê sáng quá). Web dùng c1 đến c8 (bản sáng) và ảnh cũ 2; ảnh cũ 1, 3, 4, 5 trùng góc nên không dùng nữa. Ảnh c7 đã cắt bên trái (bóng người trên kính cửa sổ), không thay bằng ảnh gốc (Drive `496_3021CML_moi_02`).

## Tiện ích sống · Vị trí kết nối của dự án (thêm 28/12/2026)
- Nội dung ở `duan.json`, khóa là mã dự án giống `p` trong data.json. `dc` địa chỉ; `mo` đoạn giới thiệu; `tt` thông tin chung (mã trong `DAQ` của index.html); `ct` tiện ích [mã trong `DATN`, mô tả]; `ha` ảnh [đường dẫn, mã chú thích trong `DAC`]; `gan` nơi gần đó [nhóm: ms/yt/hoc/vc/dc, tên, khoảng cách] (để trống khoảng cách thì hiện "Gần"). Tên nơi mới thì thêm tên tiếng Anh vào `DAP`.
- `ha` CHỈ để ảnh tiện ích thật của khu: hồ bơi, sảnh, khuôn viên, sân vườn, gym. KHÔNG đưa ban công, sân thượng, phòng trong căn (anh chê không phù hợp 28/12/2026). Ảnh view, đường phố để ở `hv` (hiện ở mục Vị trí).
- `lon`: tiện ích lớn xung quanh [mã trong `DAL`, khoảng cách]: AEON, GO! (BigC), khách sạn, Vinmec, Vincom. Anh yêu cầu phải thấy rõ các nơi này. Chưa có số chắc chắn thì để khoảng cách trống. Ảnh thật xem qua link Google Maps.
- Anh muốn NHIỀU ẢNH và thông tin kỹ, không sơ sài (28/12/2026). Có ảnh mới thì thêm vào `ha`. Ảnh trên mạng: anh muốn lấy thêm cho sinh động, nhưng chỉ dùng ảnh có giấy phép cho dùng lại (Wikimedia Commons, CC BY, CC BY-SA, public domain) và phải ghi tác giả, giấy phép trong `DAV` của index.html; file là `img/dd-*.jpg` (đã cắt khung). Không lấy ảnh của chủ đầu tư hoặc môi giới khác. Nơi nào trong `gan` có tên trong `DAV` thì ảnh tự hiện ở mục Vị trí.
- Hiện ở trang dự án và ở trang chi tiết căn; cả hai mục Tiện ích và Vị trí ĐÓNG SẴN ở mọi nơi, bấm mới hiện (anh yêu cầu tối 28/12/2026). Dự án chưa có trong `duan.json` thì không hiện. Không ghi SĐT ở mục này.
- Khoảng cách lấy từ các trang giới thiệu dự án ngày 28/12/2026, là số ước tính.
- 28/12/2026 (đợt 2): anh yêu cầu điền ĐỦ tiện ích và vị trí từng dự án; ảnh căn hộ anh tự thêm sau, không tự lấy ảnh căn từ Drive lên web.
- Khoảng cách trong `duan.json`: số có nguồn thì giữ; chỗ thiếu tính theo đường ô tô (tọa độ Google Maps, tuyến đường OSRM/OpenStreetMap), làm tròn, là số ước tính. Nhóm `an` = ăn uống: quán gần nhất trên Google Maps (12/2026), 3 quán ăn + 2 café mỗi dự án; quán đóng cửa thì xóa dòng đó. Khoảng cách nhóm này và của 203 Lạch Tray là ước tính (đường chim bay nhân 1.35). 203 Lạch Tray: tọa độ ước theo quán ở số 215 cùng đường. Không đưa ảnh trong thư mục "ẢNH BẤT ĐỘNG SẢN" (lưu từ bài Facebook của người khác) lên web.
- Nhóm `kcn` = khu công nghiệp, cảng. Bản đồ Google nhúng trong mục Vị trí kết nối, từ khóa bản đồ từng dự án ở `DAB` trong index.html.

## Giao diện mới (anh duyệt 28/12/2026)
- Toàn bộ kiểu dáng mới nằm ở khối `<style id="moi">` cuối index.html: nền trắng, xanh đậm #0b2a4f, vàng #a87708, bo góc 8px. Sửa màu, cỡ chữ thì sửa ở đây.
- Tiện ích lớn và ảnh địa danh là thẻ vuốt ngang (`.vuot`). Khoảng cách hiện 1 nơi gần nhất mỗi nhóm, nút `.dax` mở hết.
- Trang khách vẫn KHÔNG có số điện thoại hay Zalo, chưa thêm nút liên hệ khi anh chưa chốt.

## Mặt bằng căn hộ ở trang chi tiết (thêm 28/12/2026, anh yêu cầu)
- Mở chi tiết căn là hiện luôn mặt bằng, bấm để phóng to. Căn chưa có bản vẽ rõ thì mục này tự ẩn, không đoán.
- Hình ở `matbang/<loại>.svg` (đuôi `-g` là bản đối xứng), bảng tra số căn ở `matbang.json`. Cả hai do `python3 scripts/mat_bang.py` tạo ra: sửa trong script rồi chạy lại, không sửa tay. Căn mới về tự có mặt bằng theo mã căn.
- Hình TỰ VẼ LẠI theo bản vẽ công bố của dự án (nguồn từng dự án ghi trong script), không đăng ảnh gốc của chủ đầu tư. Hình KHÔNG ghi số căn hay vị trí trên tầng.
- Hoàng Huy Commerce: tòa Camellia và Tulip đối xứng với Lotus. Phiếu căn 19 của Lotus, Camellia vẽ ngược so với mặt bằng tầng, đã theo mặt bằng tầng. Riêng căn 01 Tulip và 01 Camellia theo ẢNH THẬT (sửa 31/12/2026): 701 CML, 2301 và 2901 Tulip đều có bếp bên phải khi nhìn ra ban công, tức là hình `hc-44` không lật.
- Chưa có: Vinhomes Marina, Water Front, Văn Cao, Vinhomes Imperia, Làng Việt Kiều, Lê Hồng Phong, Lạch Tray (nhà riêng, phải xin chủ nhà); Minato căn 05, 12B, 18 đến 21; Lakeside các số ngoài bảng; Sentosa căn 04, 05 và tầng 5, 6.
- Minato, Lakeside, Diamond Crown và một số loại Sentosa: bản vẽ không ghi (hoặc ghi lệch tổng) m² từng phòng nên không hiện m² từng phòng.
- Hoàng Huy Commerce (28/12/2026, đợt 2): vẽ đủ cửa từng phòng, cửa sổ, bếp, sofa, bàn ăn, giường, tủ, thiết bị vệ sinh đúng vị trí trên bản vẽ từng căn (`FU` trong script), anh chê bản nét phẳng là hoạt hình nên dùng ẢNH DỰNG 3D chụp từ trên xuống: `python scripts/dung_3d.py <loại>` (cần bpy, shapely) ra `matbang/anh/<loại>.webp`, rồi chạy `mat_bang.py`. Đổi vị trí phòng, đồ đạc thì phải dựng lại ảnh. Trên hình CHỈ ghi tên phòng, m² để ở bảng dưới hình (anh chốt tối 28/12/2026). 5 dự án còn lại đã duyệt và làm cùng kiểu tối 28/12/2026 (xem dòng dưới). Anh muốn dùng ảnh gốc của chủ đầu tư: chỉ thay khi anh gửi file và chủ đầu tư cho dùng.
- Sentosa, Minato, Lakeside Garden, Hoàng Huy Grand, Diamond Crown (28/12/2026): ảnh dựng 3D cho cả 28 loại căn, cửa và đồ đạc khai theo mét trong `scripts/do_dac.py` (cách viết ở đầu file; chạy `mat_bang.py` sẽ đổi sang `FU`, danh sách lỗi ở `DO_LOI` phải rỗng). Dựng: `python3 scripts/dung_3d.py <loại> 1.6 32`, 32 mẫu nhìn giống 96 mà nhanh gấp đôi. Hoàng Huy Grand và Lakeside 65.8/91.9/95.2: bản vẽ không ghi rõ cửa chính nên không vẽ mũi tên. Diamond Crown 28 và Minato không ghi m² từng loại nên tỉ lệ đồ đạc là ước theo `TL`.

## Đi từng phòng ở trang chi tiết (31/12/2026, anh cho làm thử)
- Căn đã xếp ảnh theo phòng thì khung ảnh trong trang chi tiết có dãy nút tên phòng (Phòng Khách, Bếp, Ngủ 1, WC…), bấm là nhảy tới ảnh phòng đó, vuốt ảnh thì nút tự đổi theo. Căn có mặt bằng thì kèm sơ đồ nhỏ, chấm cam là chỗ đứng chụp, bấm vào phóng to mặt bằng. Căn chưa xếp vẫn hiện khung ảnh cũ.
- Anh chê bản có 3D bị giật (31/12/2026): chỉ vuốt ảnh thật, KHÔNG thêm lại 3D, hiệu ứng chiều sâu hay thứ gì phải vẽ lại khi vuốt.
- Nhãn từng ảnh ở `phong.json`, khóa là tên file ảnh, nên đổi thứ tự ảnh trong `im` không sao. Ghi mã phòng rồi chạy `python3 scripts/xep_phong.py` (cách ghi ở đầu file). Lệnh này tự điền tỉ lệ ảnh, gỡ nhãn của ảnh đã xóa hoặc đã thay nội dung, và đếm căn chưa xếp. `python3 scripts/xep_phong.py tam ra.jpg 3` ghép ảnh 3 căn chưa xếp kế tiếp thành một tấm để xem mà ghi nhãn.
- PHẢI xem từng ảnh rồi mới ghi, không đoán theo số thứ tự. Tên phòng theo mặt bằng của căn (Ngủ 1, WC 2…); căn không có mặt bằng mà phân biệt được hai phòng ngủ thì đánh số theo ảnh.
- Thay ảnh mà giữ nguyên tên file thì chạy lại lệnh trên rồi ghi lại nhãn. Thêm ảnh mới chưa ghi nhãn thì ảnh đó nằm ở nút Ảnh Khác.
- Ghi chỗ đứng chụp thì so ảnh với hình đang hiện trên web: bếp, cửa ban công, cửa phòng phải đúng bên. Ảnh ngược với hình nghĩa là mặt bằng đang lật sai, sửa `BANG` trong `scripts/mat_bang.py` trước. Mặt bằng của căn đổi loại thì sơ đồ nhỏ tự ẩn cho tới khi ghi lại vị trí.
- Đợt đầu 10 căn: WF-407, WF-029, Lakeside A0803, 2301 Tulip, 2912 Lotus, VM-225, VM-513, Lạch Tray 304, Sentosa 1912A, DOJI 3008A.

## Nguồn Doji / Golden từ nhóm Zalo chị Hồng (thêm 29/12/2026)
- Mã trong nhóm: 2 số đầu là loại (66 studio, 79 một ngủ/1.5 ngủ, 68 hai ngủ, 88 ba ngủ), 4 số sau là tầng + số căn (792605 = căn 2605).
- Phân tòa: tin ghi "Golden Crown" là `GOLDEN CROWN`, còn lại là `DOJI` (Diamond Crown). Tòa lấy theo chữ ghi trong tin (anh chốt 29/12), mặt bằng chỉ dùng để điền diện tích, hướng. Diamond: studio 01, 05A, 16, 18A, 29, 31, 34; 1 ngủ + 02, 03, 05, 15, 18, 27, 28, 32, 33; 2 ngủ 06, 08 đến 11, 12A, 15A, 19, 20, 22 đến 25, 30, 35; 3 ngủ 08A, 12, 21, 26 (chungcudoji.vn). Golden (goldencrown-haiphong.vn, tầng 22-38): 1 ngủ 02, 28 = 34.8 m², 08A, 23 = 39.3 m²; 05A = 81.6 m² (2.5 ngủ); 3 ngủ 05, 06, 24, 25; không có studio. Dấu hiệu qua ảnh: phòng tắm Diamond ốp đá đen, Golden ốp trắng vân mây.
- `phi`: {q: phí quản lý, i: internet}, 1 = đã bao, 0 = chưa bao. `kd`: true = căn không đồ. Web hiện dưới giá, trong tin copy, bài đăng. Cập nhật kho phải GIỮ hai trường này.
- Diện tích Diamond, Golden lấy thông thủy theo mặt bằng tầng của chủ đầu tư (anh yêu cầu 29/12/2026: thiếu hoặc lệch thì tự tra web theo số căn, không hỏi). Diamond: diamondcrownhaiphong.com/du-an, số nhỏ là thông thủy. Golden: goldencrownhaiphong.com.vn/can-ho.
- Ảnh `img/doji-*`, `img/golden-*` đã chỉnh nhẹ sáng, ấm theo yêu cầu "nghệ thuật chút" của anh (chỉ đợt này). Đã bỏ hoặc cắt ảnh có người, bóng người trong gương, ảnh trùng, ảnh phối cảnh; không thêm lại.
- Golden Crown: miễn phí phí quản lý 1 năm từ ngày bàn giao (anh chốt 29/12/2026), ghi `phi.n` = 1 cho mọi căn Golden. Khi hết ưu đãi thì bỏ `n`. Khoảng cách suy từ Diamond Crown đối diện, chỉnh theo tọa độ OpenStreetMap (ước tính). Tiện ích hai tòa theo danh sách chủ đầu tư công bố, chưa kiểm tra cái nào đã mở.
- Mặt bằng 3D hai tòa (29/12/2026): 13 loại Diamond Crown dùng cho mọi số căn trừ 26, 3 loại Golden (28/02, 03/27, 05A/26). Trong `BANG`, khóa đủ tầng (vd `0908`) được ưu tiên hơn số căn: dùng khi ảnh thật khác bản vẽ. Đang có 0908, 2123, 2228, 2805A, đều chờ hỏi lại chị Hồng số căn. Duplex 01 (tầng 38 và 39) dựng theo phương án 1 ở skymansion.diamondcrownhaiphong.com, ghi trong `BANG` là `hình tầng dưới+hình tầng trên`; ảnh thật có bố trí khác bản vẽ nhưng anh chốt 29/12/2026: căn này lấy thông tin dự án. 134 m² (69 + 65) theo tin bán duplex cùng loại, 3 ngủ 3 WC theo bản vẽ (tin chị Hồng ghi 60 m²)
- Airtable: STT 527 đến 561, tên "Chị Hồng". `phi` và `kd` lấy từ Ghi chú ("ĐÃ BAO / CHƯA bao phí quản lý, internet", "KHÔNG ĐỒ"). Duplex 01: Airtable Công năng "3 ngủ", trong data.json giữ `pn` = "3 ngủ Duplex". Thư mục Drive để trống, ảnh nằm trong `img/`: không xóa `im` khi cập nhật kho.
- 904 CML (29/12/2026): 11 ảnh anh gửi, để nguyên. Ảnh 10 (WC) đã cắt mép phải vì có người trong gương, không thay bằng ảnh gốc. Ghi chú kho "12tr bao phí" chưa rõ internet nên chưa ghi `phi`.

## Xem căn 3D (đi vào trong)
- **Đang tạm ẩn trên web** (29/12/2026): đặt `BAT_3D=True` trong `scripts/mat_bang.py` rồi chạy lại file đó để hiện nút. Ảnh mặt bằng nhìn từ trên giờ chụp bằng nội thất mới: `TREN=1 python3 scripts/dung_3d.py <loại> 1.5 14` (khoảng 2 phút, ra `matbang/anh/<loại>.webp`).
- Trang `xem3d.html?k=<loại>` (giống giá trị trong `matbang.json`, thêm `!` là lật gương, `a+b` là căn hai tầng). Trang chi tiết căn tự hiện nút "Đi vào xem căn 3D" khi loại mặt bằng có trong `matbang.json` → `k3`.
- Thêm một loại: `WEB=1 python3 scripts/dung_3d.py <loại>` (khoảng 10 phút, ra `matbang/3d/<loại>.bin` và hai ảnh ánh sáng ngày, tối) → `python3 scripts/anh_bia_3d.py <loại>` → `python3 scripts/mat_bang.py`. Sửa phòng hay đồ đạc trong `mat_bang.py`, `do_dac.py` thì phải chạy lại cả ảnh mặt bằng và mô hình này.
- Sửa trang xem: sửa `scripts/xem3d.js` rồi đóng gói bằng esbuild (lệnh ở dòng đầu tệp, cần `npm i three esbuild`). Vân gỗ, đá: `scripts/van_be_mat.py`.
- Chi tiết trang trí (trần giật cấp, LED, lam gỗ, tranh, gương, đèn thả, phụ kiện bếp, lô gia mở có lan can kính) nằm ở `scripts/trang_tri.py`; sofa, giường, ghế, cây, bàn ăn chi tiết ở `scripts/do_web.py`; cả hai chỉ dùng cho mô hình 3D. Góc quay rộng khi tự tham quan do `goc_rong` trong `scripts/xuat_web.py` chọn (máy lùi ra sau tường gần). `dj-01` còn dùng nội thất kiểu cũ, cần dựng lại. `LAI=1` cùng `WEB=1` chỉ khử nhiễu và lưu lại ảnh ánh sáng. Đổi mô hình thì tăng số `?v=` trong `xem3d.html` và `scripts/xem3d.js`.
- Ảnh chụp phủ lên mô hình (nhìn như ảnh thật ở góc quay rộng): sau khi có `.bin`, chạy `ANH=1 WEB=1 python3 scripts/dung_3d.py <loại>` (khoảng 5 phút mỗi ảnh, `BUOI=n` chỉ ban ngày, `TIEP=1` bỏ qua ảnh đã có) rồi chạy lại `mat_bang.py` để ghi `matbang/3d/anh.json`. Phòng nào chưa có ảnh thì trang tự dùng ánh sáng tính sẵn. `DAU=1` chỉ tính lại góc quay.
- Nội thất và khung cảnh ngoài cửa sổ là minh hoạ, trang luôn ghi rõ điều này.

## Một link cho tất cả (anh chốt 30/12/2026)
- Bỏ chế độ khách: ai mở link nào cũng thấy đủ Copy tin, Lưu ảnh, Copy link, So sánh giá. Không tách link khách và link CTV nữa. `dLink` trong index.html chỉ dùng để đếm lượt xem.
- Tên căn giữ kiểu cũ ("Tầng 23 · Tulip"), loại căn và diện tích để ở hàng thông số bên dưới. Đã thử ghép vào tên, anh chê loạn, không làm lại.
- Bỏ câu "cập nhật mỗi ngày" ở mọi ngôn ngữ.

## Trái tim lưu căn, đầu trang gọn (anh chốt 30/12/2026)
- Đầu trang: bỏ câu giới thiệu, bảng 5 số thu thành một dòng cùng cỡ chữ "289 căn hộ · trống · sắp trống · Full" (anh chốt 31/12, không ghi số dự án), ô lọc xếp 2 cột. Lọc nhanh có thêm "Trên 20 triệu". Bỏ 3 số lượt xem / copy / lưu ảnh trên thẻ căn (vẫn đếm ở GoatCounter).
- Nút tim: lưu tối đa 20 căn trong localStorage `canDaLuu`, mỗi máy một danh sách riêng. "Đã lưu" mở bảng gửi: ảnh ghép (6 căn một ảnh), tin nhắn KHÔNG có link, và link danh sách `#ds-...`.
- Khách sợ lừa đảo nên ngại bấm link: ưu tiên ảnh và chữ, link chỉ để phụ. Ảnh, tin không ghi tên hay SĐT của chủ web; chỉ hiện SĐT mà CTV tự nhập ở cuối trang.
- Chữ trên nút (anh chốt 31/12/2026): "Lưu Ảnh Tổng Hợp", "Copy Tin", "Ghép Căn Cho Khách", "Lưu Ảnh". Tin danh sách mở đầu bằng 🏢.
- Mọi nút trên web (cả Homestay) viết hoa đầu mỗi từ, làm bằng CSS `text-transform:capitalize`, nên thêm nút mới cứ ghi chữ thường.
- Bỏ tính năng So sánh giá (anh chốt 31/12/2026): không còn nút trên ảnh, trang chi tiết, thanh dưới. Link so sánh cũ `#ss-` vẫn mở được.

## Homestay gọn thêm (anh chốt 31/12/2026, thay một phần quy tắc 23/12 và 28/12)
- Đầu trang: số khách gộp một ô (bấm mới mở), Check-in / Check-out thấp hơn, bỏ câu giới thiệu. Bỏ dòng thời gian cập nhật ở CẢ HAI trang; dữ liệu vẫn giữ `cap`, `updated`.
- Mặc định chỉ hiện căn "Còn trống"; dưới cùng có nút xem căn cần hỏi lại lịch. Muốn xem hết thì bấm "Tất cả".
- Lịch của bên nào quá 30 tiếng chưa cập nhật (`cap`) thì căn bên đó tự ghi "Hỏi lại lịch", không ghi "Trống". Vì vậy KHÔNG đổi `cap` khi chưa thật sự lấy được lịch mới.
- Tin copy ngắn: giá, ngày, khách, giờ nhận trả, tiêu chuẩn. Quy định đầy đủ chỉ ở trang chi tiết; riêng dòng có chữ VAT hoặc cọc luôn giữ trong tin.
- Trái tim (localStorage `homestayDaLuu`), "Lưu Ảnh Tổng Hợp", "Copy Tin", link danh sách `#ds-<mã>~<mã>@<nhận>_<trả>_<khách>`; cùng kiểu trang Căn hộ, sửa một trang thì sửa cả trang kia.
- 31/12/2026: file lịch bên LG đòi đăng nhập (chủ nhà có thể đã tắt chia sẻ link), lịch dừng ở 29/12.
- Biểu tượng tin homestay (anh chốt 31/12/2026): 🏢 đầu tin, 🏷️ trước giá; không dùng 🏡 và 💰.
- Tin copy, ảnh tổng hợp và danh sách đã lưu KHÔNG ghi mã LA-, LG-, MP- (anh chốt 31/12/2026), chỉ ghi tầng và tòa. Căn không có số tầng (VM-, VC-, VI-, LX-) thì vẫn ghi mã vì không có tên khác. Thẻ căn và trang chi tiết trên web vẫn giữ mã để tra cứu.
- Ghép ảnh trên canvas phải lấy ảnh qua `anhChac` (cả hai trang), không vẽ thẳng từ `new Image()`: Safari trên iPhone có lúc vẽ ra ô trống.

- Ảnh homestay không được lộ tên chủ nhà (31/12/2026): gương trong ảnh 1 và 2 của LA-11 có in tên chủ, đã xóa chữ, dùng file `hs-la-11-1m.jpg`, `hs-la-11-2m.jpg`; không thay lại bằng ảnh gốc. Ảnh mới phải xem bằng mắt gương, biển, thẻ wifi, giấy dán cửa trước khi đẩy.

- Không đăng ảnh có dòng chữ "Nội dung tạo bằng AI" ở góc (31/12/2026): đã gỡ 5 ảnh của VM-423, VM-425, VM-428, VM-429; chỉ thay bằng ảnh chụp thật, không xóa dòng chữ rồi đăng lại.

- Lạch Tray Tầng 3 (304), thêm 31/12/2026: `dn` có thêm `sg` (phí dịch vụ gồm gửi xe máy, thang máy, vệ sinh hành lang) và `i` (miễn phí internet). Thiếu `wu` / `su` nghĩa là chưa rõ tính theo người, phòng hay tháng, không đoán.

- `dn.dd`: số buổi dọn phòng miễn phí mỗi tuần (thêm 31/12/2026, VM-225).

- `nh`: 1 = chủ nhà nhận khách ngắn hạn nhưng chưa có giá (thêm 31/12/2026). Web vẫn đưa vào mục Ngắn hạn và ghi giá liên hệ. Có giá thì ghi `gn` và bỏ `nh`.
- 2912 Lotus: 6 ảnh trên web đã chỉnh màu cho đồng bộ theo yêu cầu (ảnh gốc ở Drive STT 519), không thay lại bằng ảnh gốc.
