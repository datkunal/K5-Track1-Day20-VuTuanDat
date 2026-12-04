# Chặng 2 · Đo và dựng dashboard

**Mọi số trong file này** do `work/analysis/compute.py` tính. Luật (ngưỡng, khoảng thời gian, cách lọc) khai báo ở đầu script, kết quả nằm trong `work/analysis/results.json`. Chạy lại: `python work/analysis/compute.py && python work/analysis/build_dashboard.py`.

**Phạm vi chung:**

- Người học hoạt động = tài khoản thật (sau N1) có ít nhất một dấu vết trong `02`, `04`, `05`, `07` hoặc `08`, trong khoảng **07/10–30/11** (N2). Có **590 người**.
- "Hoạt động **học**" hẹp hơn: phát video có đoạn, tự viết cho AI (không tính bấm nút), hoặc viết/nhờ nhận xét sổ. Đăng nhập trơn không tính.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Activation 7 ngày** (chỉ báo sớm) | % người học xem hết ≥1 video trong 7 ngày kể từ dấu vết đầu tiên | Dấu vết đầu: `ts` nhỏ nhất ở 02/04/05/07/08. Xem hết: `04.cac_doan_da_xem` gộp đoạn trùng chia `03.do_dai_giay` ≥ 0,9 | Outcome (gần) | Lần đầu nhận giá trị là xem trọn một bài, không phải đăng nhập |
| 2 | **Tỷ lệ xem hết video** | Cặp người × video đã mở có phần đã phát ≥ 90% | `04.video_opened`, `04.cac_doan_da_xem`, `03.do_dai_giay` | Output (gần outcome) | Core action của tính năng video |
| 3 | **Quay lại tuần sau (W1)** | Xem 6 thành phần bên dưới | 02/04/05/07/08, `ts` | Outcome | Nhịp theo buổi học, gộp tuần (Chặng 1) |
| 4 | **North Star: người học có buổi học được xử lý / tuần** | Số người trong tuần có ≥1 ngày học vừa xem hết ≥1 video, vừa tự xử lý ý (tin tự viết cho AI, không tính bấm nút, hoặc ý trong sổ) cho **cùng ngày học** | `04` + `05` (`ngay_hoc`, `cau_hoc_vien_viet`) + `07` (`ngay_hoc`) | Outcome (gần) | Ghép đủ hai nửa của core action: nạp bài và tự xử lý |
| 5 | **Độ sâu tin nhắn AI** (engagement, góc độ sâu) | % tin thuộc nhãn `hoi_sau` hoặc `neu_y_rieng` (bộ nhãn A) | `05` + nhãn model trên mẫu 300 tin (`3-labeling/labels.csv`) | Outcome (gần) | Số tin là output; tin đào sâu hoặc nêu ý mới là dấu hiệu học |
| 6 | **Dùng trợ giảng AI** (metric tính năng AI) | % người học hoạt động có ≥1 tin **tự viết** (bỏ tin bấm nút và tin chép nguyên câu gợi ý slide) | `05.cau_hoc_vien_viet`, `05.ma_hv` | Output | Đo độ phủ của tính năng |
| 7 | **Dùng Sổ hiểu bài** (metric tính năng sổ) | % người hoạt động từ 17/11 có viết ≥1 ý và nhờ Snoop nhận xét; kèm số người viết lại (lần nhờ ≥ 2) | `07.ma_hv`, `07.so_lan_nho_nhan_xet`, `08.su_kien = so_hieu_bai_reviewed` | Outcome (gần) | Viết lại bằng lời mình là dấu hiệu "hiểu" rõ nhất đang có |
| 8 | **Canh chừng: tỷ lệ tin hỏi lại khi làm bài** | % tin lúc làm bài (`dang_lam_bai` có giá trị) có `lan_hoi_thu_ve_cung_cau ≥ 1` | `05.dang_lam_bai`, `05.lan_hoi_thu_ve_cung_cau` | Output | Nếu đẩy "dùng AI" lên mà AI trả lời kém, số này tăng trước |

**Activation:**

- **Sự kiện bắt đầu:** dấu vết đầu tiên của người đó trong khoảng đo.
- **Sự kiện activation:** cặp người × video đầu tiên đạt ≥ 90% phần đã phát.
- **Khung thời gian:** 7 ngày.
- **Không dùng ngày tạo tài khoản**, vì 1.083 tài khoản tạo cùng 05/11 và 977 tài khoản tạo cùng 10/09.
- Chỉ tính người có dấu vết đầu trước 24/11, để ai cũng đủ 7 ngày quan sát: **535 người**.

**Retention (6 thành phần):**
1. **Ai:** 590 người học hoạt động sau khi lọc N1, trong khoảng 07/10–30/11.
2. **Mốc bắt đầu:** tuần (thứ Hai–Chủ nhật) có hoạt động học đầu tiên. Không dùng ngày tạo tài khoản.
3. **Hành vi tính là quay lại:** có **hoạt động học** (phát video có đoạn, tự viết cho AI, viết sổ). Đăng nhập trơn không tính.
4. **Nhịp:** tuần, gộp từ nhịp buổi học (Chặng 1).
5. **Kỳ đo:** tuần +1 (W1). Có tính thêm W2 và W3 trong `analysis/retention_weekly.csv`.
6. **Mẫu số:** người có tuần đầu từ 05/10 đến 16/11, để tuần +1 nằm trọn trong data: **377 người**.

**North Star:** người học có buổi học được xử lý mỗi tuần (metric 4) · **Chỉ báo sớm:** activation 7 ngày (metric 1) · **Chỉ số canh chừng:** tỷ lệ tin hỏi lại khi làm bài (metric 8), cùng % tin ngoài bài hoặc dò hệ thống (nhãn A).

*Nếu đội được thưởng theo North Star, có thể gian bằng cách:*

- Tăng số lời bạn học AI hiện ra để người học gõ đại một câu cho đủ "tự xử lý".
- Rút ngắn video để "xem hết" dễ hơn.

Metric 5 (độ sâu) và metric 8 (hỏi lại) là hai thứ sẽ xấu đi trước nếu gian như vậy.

## Ba giả thuyết

1. **H1.** Người học tự viết cho trợ giảng AI ngay **tuần đầu** thì quay lại tuần sau nhiều hơn, vì AI gỡ được chỗ vướng nên bài bớt nản.
2. **H2.** Phần lớn tin nhắn với AI là **bị động** (bấm nút, chép câu gợi ý, chào hỏi), nên đếm số tin sẽ phóng đại mức chủ động của người học.
3. **H3.** Với Sổ hiểu bài, **mở tab không có nghĩa là dùng**: phần lớn người mở sổ không viết ý nào. Nhưng ai đã viết thì phần lớn viết lại sau nhận xét, vì nhận xét của Snoop cụ thể.

## Lọc tài khoản (Bước 2)

| Nhóm (`01.nhom_lop`) | Số tài khoản | Có dấu vết | Quyết định | Căn cứ |
|---|---|---|---|---|
| `dev` | 5 | 3 | **Bỏ** | Tên nhóm. Hành vi dày bất thường: 3 người có 1.278 dòng video và 134 tin chat. Một tài khoản hoạt động 33 ngày khác nhau từ 16/09 đến 26/11, xuyên qua cả hai khoá |
| `labcoach-k3` | 21 | 0 | **Bỏ** | Coach, người hỗ trợ, không phải người học. Không có dấu vết nên bỏ hay giữ không đổi số |
| `(không ghi)` tạo **lẻ từng cái** | 6 (tạo 12/09, 13/10 ×2, 17/11, 26/11, 29/11) | 5 | **Bỏ** | Không thuộc đợt nhập danh sách lớp nào. Dùng ngay trong ngày tạo rồi thôi. HV730E6C và HV5C2EE7 tạo cùng 13/10, hai ngày có 105 dòng video và chat kiểu "slide này ai làm", "hi", hỏi lặp một câu. HVA13D3D tạo đúng ngày Sổ hiểu bài ra mắt (17/11). Trông giống tài khoản UAT |
| `(không ghi)` tạo theo đợt 15/09 | 47 | 4 | **Giữ** | Tạo cùng một ngày như một danh sách lớp. Tin nhắn là hỏi bài thật ("vì sao đáp án C đúng") |
| Các lớp còn lại | 2.036 | | Giữ | 2A và 2B không có ai hoạt động trong khoảng đo (2B có 1 người, chỉ một ngày 03/10). AI20K Level 2 chỉ có 17 người |

**Tác động lên số chính** (người học hoạt động / số tin chat trong khoảng đo):

| Phương án | Bỏ bao nhiêu tài khoản | Người hoạt động | Tin chat |
|---|---|---|---|
| **A · chọn:** dev + coach + 6 tài khoản (không ghi) tạo lẻ | 32 | **590** | **1.636** |
| B · bỏ hết (không ghi) | 79 | 588 | 1.636 |
| C · chỉ bỏ dev + coach | 26 | 595 | 1.656 |
| D · không lọc | 0 | 598 | 1.729 |

Không lọc thì số tin chat phình **5,7%** (1.729 so với 1.636). 73 trong 93 tin phình thêm là của tài khoản dev, 20 tin của 6 tài khoản (không ghi) tạo lẻ. Số dòng video phình mạnh hơn nữa: 3 tài khoản dev chiếm 1.278 dòng trong 47.673 dòng.

**Tài khoản có sẵn nhưng chưa dùng:**

- **1.405/2.083** tài khoản thật (67%) **không có dấu vết nào**.
- Lớp 2A và 2B có 0/296 tài khoản hoạt động trong khoảng đo, AI20K Level 2 có 17/362.
- Vì vậy mọi tỷ lệ "trên tổng tài khoản" sẽ thấp giả. Ví dụ dùng sổ ra **1,2%** (25/2.083), trong khi trên người hoạt động từ 17/11 là 8,0%.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ dev, labcoach-k3 và 6 tài khoản (không ghi) tạo lẻ | 590 người hoạt động, 1.636 tin | (a) Bỏ hết 53 tài khoản (không ghi) · (b) Không lọc | (a) 588 người · (b) 598 người, 1.729 tin | Lọc theo **cả tên nhóm lẫn cách tạo và hành vi**. 47 tài khoản tạo theo đợt 15/09 hành xử như người học thật. Bỏ cả nhóm thì mất người thật, giữ cả nhóm thì lẫn tài khoản thử |
| N2 | Ai là người hoạt động, trong khoảng nào | Có dấu vết ở 02/04/05/07/08, trong **07/10–30/11** (khoảng các file chính đều ghi) | **590** | Có dấu vết ở bất kỳ file nào, toàn bộ 10/09–30/11 | **678** | Ngoài 07/10 thì chỉ file chat ghi (05 từ 16/09, 02 từ 25/09, 04 từ 06/10). **75 người** chỉ có tin chat tháng 9 mà không có phiên hay video nào, vì lúc đó file 02 và 04 chưa ghi, chứ không phải họ không xem. Gộp họ vào thì tử số "xem video" và mẫu số "người hoạt động" lệch khoảng thời gian. File 06 không tính riêng, vì lời bạn học AI hiện ra chỉ khi đang xem video (bị động) |
| N3 | Một lượt xem là gì, thế nào là xem hết | **Cặp người × video**. Phần đã phát, **gộp đoạn trùng**, ≥ **90%** độ dài | **41,2%** (2.032/4.933 cặp). Theo người: 196/590 người (33,2%) xem hết ≥1 video | (a) Sự kiện `video_ended` · (b) cộng thẳng các đoạn, không gộp trùng · (c) mỗi lần mở là một lượt | (a) 40,1% (1.977) · (b) 42,4% (2.090) · (c) 23,0% (`video_ended` / 9.662 lần mở) | (a) `video_ended` sinh ra cả khi **tua tới cuối**: 97 cặp có `video_ended` mà thực phát dưới 90%, 61 cặp dưới 50%. Ngược lại 152 cặp phát ≥90% mà không có `video_ended`. (b) Cộng thẳng cho **946 cặp vượt 100%**, cao nhất **780%**, vì xem lại một đoạn bị cộng nhiều lần. (c) Một người mở lại 4 lần mới xem hết sẽ bị tính 1/4. Ngưỡng 90%: ở 80% là 42,5%, ở 95% là 39,6%, kết luận không đổi |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | **Viết ≥1 ý và nhờ nhận xét**, chia cho **người hoạt động từ 17/11** | **8,0%** (25/314) | (a) Mở tab sổ, cùng mẫu số · (b) viết, chia cho người hoạt động cả kỳ · (c) viết, chia cho tổng tài khoản | (a) 36,0% (113/314) · (b) 4,2% (25/590) · (c) 1,2% (25/2.083) | Mở tab ≠ dùng: Chặng 1 định nghĩa "xong" là viết lại một ý. Mẫu số phải là người **có thể** đã thấy tính năng; ai rời app trước 17/11 không thể dùng sổ |
| N5 | Thế nào là quay lại | Đếm **số ngày có hoạt động học** (≥ 2 ngày) | **38,8%** (229/590); W1 = **34,5%** | (a) ≥ 2 `session_started` · (b) ≥ 2 ngày có bất kỳ dấu vết (kể cả đăng nhập) · (c) W1 tính bằng mọi dấu vết | (a) 55,4% (327) · (b) 67,6% (399) · (c) W1 42,7% | Phiên không đo được độ dài: tab mở cả tuần chỉ có 1 phiên, còn mỗi lần làm mới trang lại sinh phiên mới (một người có 51 phiên). Một người chỉ đăng nhập rồi đi thì chưa "quay lại học". Đếm ngày học bám sát core action hơn |

**Trợ giảng AI, tin nào tính là "người học hỏi":**

- Thẻ "dùng trợ giảng AI" **không tính** tin bấm nút (525 tin) và **không tính** tin chép nguyên câu gợi ý slide (132 tin, luật 10 của bộ nhãn A, tự dò bằng cách so khớp với phần trong ngoặc kép của tin bấm nút). Kết quả: **28,6%** (169/590).
- Nếu tính cả hai loại tin đó: 34,8% (205/590).
- Tin cộc lốc (chào, "ok") vẫn đang được tính là "dùng", vì nhãn chỉ có trên mẫu 300 tin.

## Kiểm tay 10 cặp người × video (Bước 4)

10 cặp chọn ngẫu nhiên bằng `Pd.sample(10, random_state=20)`. Toàn bộ dấu vết từng cặp nằm ở [`analysis/handcheck-10.md`](analysis/handcheck-10.md).

Khớp **… / 10**. *[Đạt tự đọc từng cặp, tự kết luận rồi mới so với kết quả luật ở cuối file đó.]*

Những trường hợp lệch và vì sao: …

## Đối chiếu với AI (Bước 4)

*[Chờ chạy: hỏi một AI khác, không biết các luật ở trên, cùng data.]*

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi: **41,2%** cặp người × video đã mở (2.032/4.933). Tính theo người: **33,2%** người học hoạt động (196/590) có xem hết ≥1 video.
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi: **28,6%** (169/590, tin tự viết). Tính cả bấm nút: 34,8%. Trên mọi tài khoản thật, mọi thời gian: 14,1%.
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html`. File HTML chỉ chứa số đã tổng hợp và ảnh biểu đồ, không có chữ người học. Do `analysis/build_dashboard.py` dựng.

### A. Tổng quan (6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Activation 7 ngày | **32,5%** | Xem hết ≥1 video trong 7 ngày kể từ dấu vết đầu | 174/535 người có dấu vết đầu trước 24/11 | Outcome (gần) |
| Quay lại tuần sau (W1) | **34,5%** | Có hoạt động học ở tuần +1 | 130/377 người có tuần đầu 05/10–16/11. So sánh: nhóm bắt đầu tuần 09/11 là 38,9%, tuần 16/11 là 29,7%, khoá cũ tuần 12/10 là 4,1% | Outcome |
| North Star | **59 → 39 → 19** người | Người có ≥1 ngày học vừa xem hết video vừa tự xử lý ý, theo tuần 09/11 → 16/11 → 23/11 | Chia cho người có hoạt động học trong tuần: 22,3% → 27,7% → 13,8% | Outcome (gần) |
| Xem hết video | **41,2%** | Cặp đã mở có phần đã phát ≥ 90% | 2.032/4.933 cặp. So sánh: theo `video_ended` 40,1%, theo lần mở 23,0% | Output |
| Dùng trợ giảng AI (tự viết) | **28,6%** | ≥1 tin tự viết (bỏ bấm nút và chép gợi ý) | 169/590 người hoạt động. Canh chừng: 59/219 tin lúc làm bài là hỏi lại | Output |
| Sổ hiểu bài · viết ≥1 ý | **8,0%** | Viết và nhờ nhận xét | 25/314 người hoạt động từ 17/11. So sánh: mở tab 36,0%, viết lại 16 người | Outcome (gần) |

### B. Theo tính năng

- **Video:**
  - Đường "còn đang phát tới mốc" (`b1_video_dropoff.png`, 2.936 cặp có phát) đi từ 94,7% ở mốc 0 xuống 85,4% ở mốc 10%, rồi giảm đều tới 72,5% ở mốc 90% và 67,2% ở giây cuối.
  - Chỗ rơi lớn nhất **không nằm giữa video** mà nằm trước khi phát: 1.997/4.933 cặp (40%) mở video mà chưa phát giây nào.
- **Trợ giảng AI:**
  - Tin dồn ở ngày học 1–8 và ở vài phút đầu video (`b2_ai_where.png`).
  - **657/1.636 tin (40%) là bấm nút hoặc chép câu gợi ý.**
  - Trên mẫu 300 tin: bấm nút 33%, tự hỏi 25%, chào hỏi hoặc không về bài 18%, đáp ngắn 9%, **đào sâu 9%, nêu ý riêng 6%** (`b2b_ai_levels.png`).
- **Sổ hiểu bài** (từ 17/11):
  - 113 người mở, 25 người viết, 16 người viết lại sau nhận xét. Có 101 ý được viết, trong đó 36 ý được nhờ nhận xét ≥ 2 lần.
  - Đỉnh 27/11: 45 người mở, 9 người viết (`b3_notebook.png`).

### C. Phân nhóm người dùng (điền ở Chặng 4)

Xem `4-segments.md` và phần C của dashboard.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **40% cặp người × video được mở mà không phát giây nào** (1.997/4.933). Trong các cặp có phát, chỉ 14,6% dừng trước mốc 10%. Bỏ dở nằm ở **lúc mở**, không nằm giữa bài | Người học mở nhiều video để lướt danh sách, hoặc mở rồi chuyển tab ngay (`hidden` chiếm 62% số lần trình phát ghi) | Kiểm xem các lần mở không phát có nằm liền nhau trong một phiên không (lướt danh sách hay bỏ thật). Nếu là lướt thì đừng tính `video_opened` là "bắt đầu xem" trên mọi báo cáo |
| 2 | **40% tin gửi AI là bấm nút hoặc chép câu gợi ý** (657/1.636). Trên mẫu 300 tin, chỉ **15%** là đào sâu hoặc nêu ý riêng. **Kiểm H2: đúng** | Nút bôi đen và câu gợi ý rất tiện, người học dùng như mục lục để đọc giải thích | Báo cáo "số tin AI" phải tách theo nhãn A. Thử: sau câu trả lời cho tin bấm nút, Snoop hỏi ngược một câu ngắn để kéo người học lên mức tự trả lời (xem insight pro user ở Chặng 4) |
| 3 | **North Star giảm 59 → 39 → 19 người** qua ba tuần 09/11 → 23/11, trong khi người có hoạt động học chỉ giảm 265 → 141 → 138. Phần "tự xử lý ý" rơi nhanh hơn phần "có vào học". **Kiểm H1: chưa đủ chứng cứ.** Người tự viết cho AI ở tuần đầu có W1 là 44,0% (n = 109), người không viết là 30,6% (n = 268). Nhưng chỉ so trong những người đã xem hết ≥1 video ở tuần đầu thì chênh lệch còn **57,1% so với 52,1%** (n = 70 và 94) | Người chăm vốn vừa hỏi AI vừa quay lại; AI có thể không phải nguyên nhân. Cuối khoá, bài khó hơn hoặc người học bận hơn | Không kết luận "AI giữ chân người học". Kiểm bằng thử nghiệm: bật hoặc tắt bạn học AI hỏi ngược cho hai nửa lớp, rồi so W1 |

**Giả thuyết ở Bước 1 được kiểm:**

- **H1: chưa đủ chứng cứ.** Chênh lệch gần như biến mất khi kiểm soát việc xem video.
- **H2: đúng.** 40% tin là bấm nút hoặc chép, 51% mẫu không ở mức chủ động.
- **H3: đúng.**
  - Phần đầu: chỉ 25/113 người mở sổ có viết (22%).
  - Phần sau: 16/25 người viết có viết lại sau nhận xét (64%).
  - Nhưng n chỉ có 25 người, nên chỉ là tín hiệu.
