# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Số liệu do `work/analysis/compute.py` tính, bảng theo từng người (chỉ số đếm, không có chữ) ở `work/analysis/user_features.csv`. Nhãn A của 4 pro user nằm ở `work/analysis/pro_users_labelsA.csv`.

## Định nghĩa nhóm

Chia theo hai trục số đếm hành vi:

- **Độ đều đặn:** số ngày có hoạt động học, gồm phát video, tự viết cho AI, viết sổ.
- **Mức chủ động:** số tin tự viết (bỏ bấm nút và chép gợi ý) + số tin trả lời hoặc gọi bạn học AI, cộng thêm số ý trong sổ.

Số video xem hết **không dùng để chia nhóm**. Nhờ vậy có thể so các nhóm ở cột video mà không bị vòng lặp (lấy chính chỉ số chia nhóm ra để "phát hiện" nhóm khác nhau).

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | ≤ 2 ngày học | 458 | 77,6% |
| Học đều | ≥ 3 ngày học, không đạt điều kiện "chủ động" | 90 | 15,3% |
| Học chủ động (pro user) | ≥ 3 ngày học VÀ (≥ 5 tin tự viết hoặc trả lời bạn học AI, HOẶC ≥ 1 ý trong sổ) | 42 | 7,1% |

Mẫu số: 590 người học hoạt động (N1, N2 ở Chặng 2).

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**

- Nhóm "Học chủ động" có 41 người thuộc `AI20K Level 3-4` và 1 người thuộc `3B`. Không có ai thuộc `dev`, `labcoach-k3` hay `(không ghi)`, vì đã lọc ở N1 trước khi chia nhóm.
- Không ai lọt vào nhóm chỉ nhờ bấm nút, vì tin bấm nút và tin chép gợi ý không được đếm vào mức chủ động.
- Một trường hợp đáng ngờ còn lại (xem HV2F457E bên dưới): nhắn rất nhiều nhưng phần lớn là dò hệ thống. Người này vẫn thuộc lớp thật nên giữ, nhưng **không** được tính là "học sâu".
- **Giới hạn:** "ngày học" vẫn tính cả ngày chỉ phát video ở tab ẩn. Data không phân biệt được người để video chạy ở tab khác.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (trung vị video xem hết · tỷ lệ xem hết trên số đã mở) | Trợ giảng AI (TB tin tự hỏi · TB tin trả lời bạn học AI · TB tin bấm nút) | Sổ hiểu bài (số người viết ≥ 1 ý) |
|---|---|---|---|
| Ghé qua | 0 · 15,4% | 0,71 · 0,10 · 0,44 | 13 |
| Học đều | 7 · **64,4%** | 0,90 · 0,09 · 2,88 | 0 |
| Học chủ động | 6,5 · **55,2%** | 9,17 · 3,21 · 4,69 | 12 |

**Đọc bảng:**

- Nhóm chủ động hỏi AI gấp 10 lần nhóm học đều, nhưng **không xem hết video nhiều hơn** (55% so với 64%). Hỏi AI nhiều không đi kèm với nạp bài kỹ hơn.
- 13 người viết sổ lại nằm trong nhóm "ghé qua". Họ là người vào từ 17/11 trở đi, có ít ngày học nhưng đã thử sổ.

## Chân dung 4 pro user

Chọn 4 người có mức chủ động cao nhất trong nhóm "Học chủ động". Cả 4 thuộc `AI20K Level 3-4`.

- Đọc toàn bộ tin của họ trong `05` (157 tin), dấu vết video trong `04`. Cả 4 không viết sổ (`07` và `08` trống).
- Gắn nhãn A cho **mọi tin** của 4 người.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 6 ngày học từ 10/11 đến 28/11, nhiều phiên khuya 22h–0h. Xem hết 4/17 video đã mở | Phần lớn hỏi ở **giây 0** của video, tức hỏi trước khi xem: định nghĩa (AI, LLM, MCP), "nội dung chính hôm nay", đòi gửi file hay email, đòi API key | 49 tin: tu_hoi 24, **ngoai_bai 13, coc_loc 7**, hoi_sau 2, neu_y_rieng 1, dap_ngan 1, bam_nut 1. Sâu: **6%** | **Chỉ nhắn nhiều.** Hỏi lặp y một câu nhiều lần (T01383, T01384), dò hệ thống (T01326, T01381) | Lấy tóm tắt và định nghĩa, thử giới hạn trợ giảng | **1/5 tốt.** T01346 tốt. T01382 và T02132 gắn "ngoài bài giảng" cho nội dung ngày học 1. T01337 gắn "ngoài bài" cho MCP. T00991 mở đầu bằng đáp án quiz không liên quan | Claude, Đạt soát *[chờ]* |
| HV2CCF09 | 4 ngày học, chat dồn vào 2 phiên: 11/11 9h30–10h30 và 15/11 22h50–23h25. Xem hết 21/24 video | 30/38 tin là **trả lời Ducky và Naveen** khi họ hỏi ngược, về chuyện agent hay workflow, ngưỡng chất lượng, idempotency | 38 tin: **neu_y_rieng 14**, dap_ngan 20, hoi_sau 3, tu_hoi 1. Sâu: **45%** | **Sâu thật.** Chuỗi trả lời, nghe AI nói "gần đúng, nhưng…", rồi nêu thêm lý do (T01003, T01004, T01005) | Để hiểu: tự lập luận, không xin đáp án | **5/5 tốt.** Đúng, rõ, sửa đúng chỗ người học nói hụt (T01005, T01011) | Claude, Đạt soát *[chờ]* |
| HV949369 | 7 ngày học. Phiên đầu 08/11 22h–23h30 rất dày (20 tin), sau thưa dần. Xem hết 23/25 video | Đầu khoá hỏi khái niệm và tự tóm lại (T00660, T00662), bấm hoặc chép nhiều câu gợi ý. Từ 09/11 chuyển sang **"tóm tắt phần này" 11 lần** | 36 tin: tu_hoi 17, bam_nut 7, **neu_y_rieng 6**, hoi_sau 3, dap_ngan 3. Sâu: **25%** | **Sâu lúc đầu, sau thành lấy tóm tắt** | Đầu: để hiểu. Sau: lấy bản tóm tắt | **4/5 tốt.** T00669: Snoop đọc nhầm ngữ cảnh, nói về "2 câu quiz bạn đã làm" trong khi người học đang tự lấy ví dụ | Claude, Đạt soát *[chờ]* |
| HVE1F2C5 | 7 ngày học. Phiên dài 10/11 10h25–12h50, rồi rải 11/11, 17/11, 19/11. Xem hết 15/21 video | Tự viết lại prompt và nêu lý do (T00846, T00847), xin ví dụ, hỏi đề mini lab. Có chuỗi "tôi không hiểu", "giải thích đi", "cho ví dụ" (T01726–T01728) | 34 tin: **hoi_sau 9**, dap_ngan 9, tu_hoi 8, **neu_y_rieng 5**, bam_nut 3. Sâu: **41%** | **Sâu thật**, nhưng có lúc bị kẹt | Để hiểu | **3/5 tốt.** T01141: Snoop từ chối "chưa có căn cứ" vì video mới ở 00:45. T01727: gần như lặp nguyên câu trả lời trước, không đổi cách giải thích dù người học nói chưa hiểu | Claude, Đạt soát *[chờ]* |

**Kết luận độ sâu:** cả 4 đều "chủ động" theo số đếm, nhưng chỉ **2/4 sâu thật**. 1 người sâu lúc đầu rồi chuyển sang lấy tóm tắt, 1 người chỉ nhắn nhiều. Tính chung, 43/157 tin (27%) là đào sâu hoặc nêu ý riêng, cao hơn mức 15% của mẫu 300 tin toàn bộ.

## So với số đông

- **Pro user trả lời bạn học AI; số đông thì không.**
  - Nhóm "Học chủ động" trung bình 3,2 tin trả lời bạn học AI mỗi người, nhóm "Học đều" 0,09, nhóm "Ghé qua" 0,10.
  - Trên toàn data, lời bạn học AI hiện ra 16.577 lần nhưng chỉ có 223 tin trả lời.
- **Chỗ giống nhau:** cả pro lẫn số đông đều dùng nút bôi đen, câu gợi ý và yêu cầu tóm tắt rất nhiều. Ở pro, mức này còn cao hơn (TB 4,7 tin bấm nút mỗi người).
- **Có dạy cho nhóm khác được không:** được, qua thiết kế. Hành vi tạo ra chiều sâu, tức trả lời câu hỏi ngược, đang có sẵn trong sản phẩm, chỉ là hiếm khi được dùng.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Chiều sâu của pro user đến từ việc trả lời bạn học AI hỏi ngược, không đến từ việc tự hỏi Snoop.**
   - **20/26 tin `neu_y_rieng`** của 4 pro user là tin trả lời (`kieu = reply`).
   - Dẫn chứng: HV2CCF09 ở T01004 và T01422, HV949369 ở T00676 và T00686, HVE1F2C5 ở T00899. Mỗi tin là một lần người học nêu lý do sau khi Ducky hoặc Naveen nói "gần đúng, nhưng…".
   - Trong mẫu 300 tin, 11/18 tin `neu_y_rieng` cũng nằm trong nhóm nhu cầu `thao_luan_voi_ban_hoc_ai`.
2. **Nhắn nhiều không có nghĩa là học sâu. Một phần pro user dùng Snoop như máy tóm tắt hoặc để thử, và đôi khi Snoop từ chối nhầm.**
   - HV2F457E: 20/49 tin là chào hoặc ngoài bài (đòi chép file T01326, đòi API key T01381).
   - HV949369: 11 lần "tóm tắt phần này" (T01780, T01906).
   - Phía Snoop: gắn "ngoài bài giảng" cho nội dung ngày học 1 (T01382, T02132), và từ chối một câu hỏi trong bài (T01141).

**Đề xuất cho sản phẩm:** sau mỗi câu trả lời cho tin **bấm nút** hoặc **yêu cầu tóm tắt**, cho Ducky hoặc Naveen hỏi ngược đúng **một** câu ngắn về chính ý vừa giải thích. Cơ chế "gần đúng, nhưng…" đang chạy tốt ở pro user (5/5 câu trả lời tốt với HV2CCF09). Đo bằng % tin `neu_y_rieng` và North Star, canh chừng bằng % tin `ngoai_bai` (dấu hiệu người học bực vì bị hỏi nhiều, ví dụ T00210, T00153 trong mẫu).

**Sự kiện còn thiếu:**

- **Kết quả của câu hỏi bật lên giữa video** (chọn gì, đúng hay sai, lần thử thứ mấy). Đây là dấu vết gần "hiểu bài" nhất mà log không ghi.
- Thêm một cột **nguồn tin** (gõ tay / bấm nút bôi đen / bấm chip gợi ý). Hiện phải dò bằng so khớp chuỗi.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** **Chưa đủ chứng cứ** để nói Preclass giúp người học hiểu bài. Log không ghi kết quả câu hỏi, và chỉ khoảng một phần ba người học nạp trọn bài trong tuần đầu. Tính năng AI **đáng đầu tư tiếp, có điều kiện**: đầu tư vào phần hỏi ngược, nơi đang sinh ra chiều sâu, chứ không vào việc tăng số tin.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **32,5%** activation 7 ngày | Xem hết (≥ 90% phần đã phát, gộp đoạn trùng) ít nhất 1 video trong 7 ngày kể từ dấu vết đầu tiên | 174 / 535 người học có dấu vết đầu trước 24/11 (đã lọc test, UAT, dev) |
| **59 → 19** người/tuần (22,3% → 13,8%) North Star | Người có ≥ 1 ngày học vừa xem hết ≥ 1 video, vừa tự xử lý ý (tin tự viết cho AI, không tính bấm nút, hoặc ý trong sổ) cho cùng ngày học | Tuần 09/11 → 23/11. Tỷ lệ chia cho người có hoạt động học trong tuần (265 → 138) |
| **15%** tin đào sâu hoặc nêu ý riêng; **77%** tin nêu ý của pro user là trả lời bạn học AI | Nhãn A `hoi_sau` + `neu_y_rieng` (model Claude Opus 5.5, độ khớp với nhãn tay ở `3-labeling/agreement.md`) | Mẫu ngẫu nhiên 300 tin (seed 300) · 26 tin `neu_y_rieng` của 4 pro user |

**Một đề xuất cho đội sản phẩm:** cho bạn học AI hỏi ngược một câu sau mỗi lần giải thích tin bấm nút hoặc tóm tắt. Thử trên một nửa lớp và so % tin nêu ý riêng cùng W1 với nửa còn lại. Đây cũng là cách kiểm H1, thay vì suy từ tương quan.

**Một điều tracking còn thiếu:** kết quả trả lời câu hỏi bật lên giữa video (đúng hay sai, lần thử). Thiếu nó thì không đo được "hiểu bài", chỉ đo được "có làm".
