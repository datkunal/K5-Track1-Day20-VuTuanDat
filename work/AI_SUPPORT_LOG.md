# AI Support Log

**Công cụ:** Claude Code, model Claude Opus 5.5 (`claude-opus-5-5`), chạy trên máy của Đạt và đọc thẳng các file CSV. Dữ liệu đi qua API của Anthropic, theo điều khoản API không dùng để huấn luyện. Người dùng: Vũ Tuấn Đạt (làm một mình).

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| Chuẩn bị | Tạo repo từ template lớp bằng `gh`, đọc đề, đọc 8 file data | — | Đạt chọn làm một mình, ưu tiên lab 20 trước lab 19 |
| 1 · Hiểu sản phẩm | Đối chiếu từng bước dùng thử với file, sự kiện, cột. Tìm chỗ dấu vết có thể nói sai (ví dụ `video_ended` khi tua, `hidden`). Tính nhịp từ `04` | Khi chép số vào bài, AI dùng con số "2.028 cặp mở mà chưa phát" lấy từ một lần chạy script còn lỗi. Số đúng là 1.997 | Đã sửa sau khi chạy lại. Ảnh chụp và nhận xét câu trả lời của Snoop: Đạt tự dùng app và tự viết |
| 2 · Lọc tài khoản | Liệt kê nhóm lớp, ngày tạo tài khoản, hành vi từng nhóm lạ (dev, labcoach, (không ghi)) | — | Quyết định giữ 47 tài khoản (không ghi) tạo theo đợt 15/09, chỉ bỏ 6 tài khoản tạo lẻ: AI đề xuất, *[Đạt xác nhận]* |
| 2 · Tính số, ngã rẽ | Viết `work/analysis/compute.py`: luật ở đầu file, mỗi ngã rẽ tính hai đến bốn phương án | **(1)** Bản đầu gắn độ dài video chỉ cho cặp đã phát, nên 2.028 cặp chỉ mở mà chưa phát bị loại khỏi mẫu số. Tỷ lệ xem hết vì vậy ra 69% thay vì 41%. Phát hiện được vì số cặp bị loại lớn bất thường, trong khi chỉ 6 video thiếu độ dài. **(2)** Bản đầu chỉ dò tin bấm nút theo mẫu câu, bỏ sót 132 tin chép nguyên câu gợi ý slide | Sửa cách gắn độ dài (lấy từ danh mục 03 cho mọi cặp), chạy lại toàn bộ. Thêm luật 10 vào script, nên thẻ "dùng AI tự viết" đổi từ 29,8% xuống 28,6% |
| 2 · Kiểm tay | AI chọn ngẫu nhiên 10 cặp và in toàn bộ dấu vết ra `analysis/handcheck-10.md`. Kết quả luật để riêng ở cuối file | — | Đạt tự đọc và kết luận *[chờ]* |
| 2 · Đối chiếu với AI | *[Chờ: hỏi một AI khác, không biết các luật của bài, hai câu hỏi của đề]* | | |
| 2 · Dashboard | Viết `build_dashboard.py`, vẽ biểu đồ bằng matplotlib, chụp ảnh bằng trình duyệt headless | — | Chọn 6 thẻ, định nghĩa và mẫu số: AI đề xuất, *[Đạt duyệt]* |
| 3 · Bộ nhãn B | AI đọc 50 tin mẫu (seed 50), đề xuất 7 nhãn và nhãn cho từng tin | Ban đầu gắn T00233 ("k biết", không có ngữ cảnh) là thảo luận | Đã đổi sang `khac`, nên nhãn "khác" lên 8% |
| 3 · Gắn tay 30 tin | **Không dùng AI để gắn.** Nhãn model của 30 tin để ngoài repo cho tới khi Đạt gắn xong. Sau khi Đạt gắn xong, AI chỉ ra 3 tin (T01544, T01075, T01068) trùng nguyên văn câu gợi ý slide, kèm số tin nút làm bằng chứng | — | Đạt tự gắn cả 30 tin. Khi xem bằng chứng, Đạt **quyết giữ `tu_hoi`** làm nhãn chốt cho 3 tin đó (ghi ở `ghi_chu`) |
| 3 · Prompt, chạy model | Model = Claude Opus 5.5 qua Claude Code. Đọc theo lô 50 tin kèm ngữ cảnh (lời AI đang được trả lời, tin trước trong 45 phút). Gắn 30 tin phiếu tay bằng v1, 300 tin mẫu bằng v2 | v1 gắn `tu_hoi` cho 3 tin phiếu tay thực ra là chép câu gợi ý slide (T01544, T01075, T01068), vì model không có ngữ cảnh đó | v2 thêm cờ `[GOI_Y]` và `[CHEP_AI]` do script dò, cùng 3 chỗ làm rõ (xem `prompt.md`). Kết quả: v1 khớp 28/30 với nhãn chốt; trên 15 tin sau v1 khớp 14/15, v2 khớp 11/15. v2 tụt vì 3 tin chép gợi ý, chi tiết ở `agreement.md`. Hai lỗi v1 (T00399, T00350) đều thuộc nhãn `hoi_sau` |
| 4 · Phân nhóm, pro user | AI tính nhóm, đọc toàn bộ 157 tin của 4 pro user, gắn nhãn A, chấm 5 câu trả lời của Snoop cho mỗi người | Rủi ro: AI có thể gom nhầm kiểu hành vi | Mỗi insight dẫn mã tin từ ≥2 người. *[Đạt mở lại các mã tin dẫn chứng để kiểm]* |
| 4 · Trả lời sếp | AI nháp kết luận, ba con số, đề xuất, tracking còn thiếu | — | *[Đạt chốt kết luận]* |

**AI không làm:** gắn tay 30 tin, dùng thử app, viết nhận xét về câu trả lời của Snoop, kiểm tay 10 cặp. Không file nào trong `work/` chép chữ dài của người học. Trích dẫn dưới 20 chữ, dẫn bằng mã tin.
