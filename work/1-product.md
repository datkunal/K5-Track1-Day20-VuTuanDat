# Chặng 1 · Hiểu sản phẩm

> Mỗi bước dùng thử ở dưới được đối chiếu với mô tả data (`docs/data-dictionary.md`) và với chính data. Phần ảnh chụp và nhận xét về câu trả lời của Snoop là do Đạt tự dùng app rồi tự ghi.

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào Lớp học AI | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** có vào app, bằng thiết bị gì, mở màn nào. **Không nói được:** phiên kéo dài bao lâu (không có sự kiện kết thúc phiên; `logged_out` chỉ có 75 dòng trên 1.939 phiên). Một người để tab mở cả tuần vẫn chỉ có 1 `session_started` |
| Chọn module, xem video ≥ 3 phút | `04_video_events`: `video_opened`, rồi nhiều dòng `video_segments_flushed`, có thể có `video_ended` | `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi` (pause / hidden / unmount / ended), `so_lan_chuyen_tab` | **Nói được:** đoạn nào đã **phát**. **Không nói được:** có **nhìn** hay không. Video vẫn phát khi người học chuyển tab (`ly_do_ghi = hidden` chiếm 18.197/29.373 dòng flush). Có thể nói sai: tua thẳng tới cuối vẫn sinh `video_ended`. Có 97 cặp người × video có `video_ended` mà phần thực phát dưới 90% |
| Tua video | `04_video_events`: `video_seeked` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Nói được:** tua từ đâu tới đâu, có vượt câu hỏi bật lên không (24/5.732 lần tua vượt câu hỏi). **Không nói được:** vì sao tua (đã biết rồi, hay chán) |
| Trả lời câu hỏi bật lên giữa video | **Không có file nào ghi đáp án đúng/sai.** Chỉ thấy gián tiếp: nút "Vì sao mình chọn sai câu này?" trong `05_tutor_chat`; cột `dang_lam_bai` (`da_lam`, `chua_lam`…) | `cau_hoc_vien_viet`, `dang_lam_bai`, `lan_hoi_thu_ve_cung_cau` | **Không nói được:** người học trả lời đúng hay sai. Đây là dấu vết **gần "hiểu bài" nhất mà lại không có**. Chỉ biết có người sai khi họ bấm nút hỏi vì sao |
| Hỏi Snoop một câu | `05_tutor_chat`: 1 dòng, `kieu = question`, `kenh = video_question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `video`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào, AI trả lời gì, mất bao lâu. **Không nói được:** người học đọc câu trả lời chưa, có hiểu ra không (không có nút "đã hiểu" hay chấm điểm câu trả lời). Có thể nói sai: tin trông như "tự gõ" nhưng thực ra chép y câu gợi ý trên slide (132 tin như vậy) |
| Bạn học AI lên tiếng, mình trả lời | `06_ai_classmate_messages` (lời AI hiện ra) + `05_tutor_chat` với `kieu = reply`, `kenh = video_discussion_reply` | `agent`, `loi_ai_ma`, `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | **Nói được:** lời nào hiện ra ở giây nào, người học có trả lời không. **Không nói được:** người học có đọc lời AI không, nếu họ không trả lời. Có 16.577 lần lời AI hiện, chỉ 223 tin trả lời. Lời AI hiện lại khi xem lại đoạn đó, nên đếm dòng 06 sẽ đếm trùng |
| Bôi đen câu gợi ý trên slide, bấm hỏi | `05_tutor_chat`: câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" | `cau_hoc_vien_viet` | **Nói được:** đây là tin bấm nút, không phải tự viết. **Có thể nói sai:** data không có cột "nguồn tin". Muốn tách phải dò mẫu câu. Tin bấm chip gợi ý (nếu có) trông y như tin tự gõ |
| Mở Sổ hiểu bài, viết một ý, nhờ Snoop nhận xét | `08_notebook_events`: `so_hieu_bai_opened` → `so_hieu_bai_reviewed`; `07_notebook_entries`: 1 dòng cho ý đó (bản cuối) | `so_y_da_viet`, `lan_nho_nhan_xet`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | **Nói được:** mở sổ, viết, nhờ nhận xét mấy lần. **Không nói được:** các bản nháp trước (07 chỉ giữ bản cuối). `so_hieu_bai_closed` chỉ có 19 dòng trên 499 lần mở, nên không đo được thời gian ở trong sổ |

**Việc không để lại dấu vết:** đọc câu trả lời của Snoop; đọc lời bạn học AI mà không trả lời; đáp án câu hỏi bật lên đúng hay sai; nhìn màn hình thật hay để video chạy ở tab khác.

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

*Đạt tự chụp khi dùng thử app (04/12). Đạt làm câu 1/12 phần Ôn tập, chọn A (sai), rồi hỏi Snoop "tại sao là lỗi hành vi".*

Câu trả lời đó có giúp bạn hiểu không, vì sao (Đạt viết): **"Trả lời giúp tôi hiểu hơn vì có 1 câu tự hỏi lại làm tôi tự ngẫm lại bài."**

**Đối chiếu lần dùng thử này với data** (Claude ghi, Đạt duyệt):

- **Dấu vết:** câu hỏi này sẽ thành 1 dòng trong `05_tutor_chat`, `kieu = question`. `dang_lam_bai` có giá trị vì đang ở câu ôn tập. Đây là tin **tự gõ**, khác với tin do nút "Vì sao mình chọn sai câu này?" sinh ra.
- **Màn hình hiện rõ "Chưa đúng, đáp án là C", nhưng data không có cột đúng/sai.** Như vậy thông tin gần "hiểu bài" nhất có trên giao diện mà không vào log. Đây là điều tracking còn thiếu ở Chặng 4.
- **Câu trả lời kết thúc bằng một câu hỏi ngược** ("Giờ bạn thử tự hỏi: dashboard xanh thì che mất loại lỗi nào?"). Chính câu này làm Đạt ngẫm lại bài. Điều này khớp với insight ở Chặng 4: chiều sâu đến từ lúc người học bị hỏi ngược. Log chỉ ghi được câu hỏi ngược đó nếu người học trả lời.
- **Tính năng trên app mà data không có:**
  - Bộ câu "Ôn tập" có lời giải và nút "Hỏi Snoop" gắn với đúng câu đang làm (khung "Đang hỏi về câu hỏi nhanh: …").
  - Bộ đếm chuỗi ngày học (biểu tượng 🔥 ở thanh trên).
  - Dòng ghi chú "Câu trả lời được grounding theo nội dung buổi học".

  Bản xuất data (30/11) không có sự kiện nào cho các tính năng này.

## Core Action Card (Bước 2)

**Core job của người học:** trước buổi lớp, nắm được ý chính của ngày học, đủ để vào lớp theo kịp và tự giải thích lại được, mà không phải ngồi xem lại cả buổi.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · đi hết nội dung một ngày học trước buổi lớp · bằng video, trợ giảng và sổ · **xong** khi đã xem hết các video chính của ngày học đó VÀ tự xử lý ít nhất một ý (tự hỏi, trả lời bạn học AI có lý do, hoặc viết ý vào sổ) | Người học tự giải thích lại được một ý của bài: một tin `neu_y_rieng`, hoặc một ý trong sổ được Snoop nhận xét là đúng | "Mở app" hay "mở video" chỉ cho biết người học có ghé. Data cho thấy 1.997/4.933 cặp người × video (40%) được mở mà chưa phát giây nào, và trung vị chỉ 2 ngày học mỗi người |
| Xem video | Người học · xem một video bài giảng · **xong** khi phần đã phát (gộp đoạn trùng) ≥ 90% độ dài | Không quan sát được trực tiếp. Gần nhất là trả lời đúng câu hỏi bật lên, mà data không ghi | `video_opened` không phải xem: 4.933 cặp đã mở, chỉ 2.032 cặp phát ≥90%. Còn `video_ended` có thể sinh ra khi tua tới cuối |
| Trợ giảng AI | Người học · tự hỏi hoặc trả lời một chỗ mình vướng · **xong** khi người học hỏi tiếp đúng ý đó (đào sâu) hoặc nêu lại được bằng lời mình | Người học nêu ý riêng có lý do sau khi được AI giải thích hay hỏi ngược | "Gửi tin cho AI" là output. 40% tin trong khoảng đo là bấm nút hoặc chép câu gợi ý, 18% mẫu là chào hỏi, dò hệ thống. Tin nhiều không có nghĩa là hiểu |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · **xong** khi đã nhờ Snoop nhận xét VÀ viết lại theo nhận xét (lần nhờ nhận xét ≥ 2) | Bản viết lại được Snoop nhận xét là đã đúng ý chính | "Mở tab sổ" là thao tác: 113 người mở, chỉ 25 người viết |

**Với trợ giảng AI, khi nào một lượt hỏi đáp đã "xong việc"?** Không phải khi AI trả lời xong, mà khi người học làm được gì đó sau câu trả lời. Data **không có** dấu vết trực tiếp. Gần nhất là: (a) tin tiếp theo của cùng người là `hoi_sau` hoặc `neu_y_rieng`, tức là họ nối tiếp được; (b) sau khi bấm "Vì sao mình chọn sai", không hỏi lại cùng câu (`lan_hoi_thu_ve_cung_cau` không tăng). Cả hai đều phải tự suy.

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (xem hết bài của một ngày học và tự xử lý ý) thường xảy ra **dồn vào đúng một ngày lịch cho mỗi ngày học, đôi khi lan ra 1 ngày trước hoặc sau**, vì khoá học đẩy một ngày học mới mỗi ngày làm việc và người học học bài trước buổi lớp tương ứng. Vì vậy nhịp đo hợp là **theo buổi học, gộp lên thành tuần** để báo cáo, không phải DAU (ngày nghỉ và ngày không có buổi sẽ làm DAU tụt giả).

**Quan sát từ `04_video_events.csv`** (khoá hiện tại AI20K Level 3-4, sự kiện `video_opened`):

- Mỗi ngày học có một ngày "đỉnh" rõ ràng: ngày học 1 và 2 là 09/11, ngày học 3 là 11/11, ngày học 5 là 12/11, ngày học 6 là 13/11, ngày học 8 là 16/11, ngày học 9 là 17/11…
- Tính chung, **48,7%** số lần mở video rơi vào trong khoảng ±1 ngày quanh ngày đỉnh của ngày học đó. Có ngày lên tới 78,7% (ngày học 8).
- **Thứ Hai chiếm 22,9%** lượt mở, còn thứ Bảy và Chủ nhật mỗi ngày chỉ khoảng 8–9%. Giờ cao điểm là 9h sáng (1.549 lượt) và 22–23h đêm (khoảng 1.430 lượt).
- Số người có hoạt động học mỗi ngày đỉnh 183 người (10/11), rồi giảm dần còn khoảng 40–75 người/ngày ở tuần cuối tháng 11.
- Máy tính chiếm 1.688/1.884 phiên, nên người học chủ yếu ngồi vào bàn để học, không mở app lẻ tẻ trên điện thoại.

**Nhịp thật có khớp với điều đoán không?** Khớp phần "đi theo buổi học". Có hai điều không đoán trước:

1. Ngày học 1 bị xem lại nhiều về sau (đỉnh thứ hai vào 27/11), nên một phần người học quay lại ôn hoặc người mới vào học bù từ đầu.
2. Khoá cũ (3A/3B) gần như không quay lại: chỉ 4,1% người bắt đầu tuần 12/10 có hoạt động học ở tuần kế tiếp.

**Hệ quả:** người chỉ vào app 2 lần một tuần, đúng đợt học bài mới, là người dùng **tốt** chứ không kém. Vì thế retention dùng "có hoạt động học trong tuần kế tiếp", không dùng "vào app mỗi ngày".
