# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:**

- Lấy từ `05_tutor_chat.csv`, sau khi lọc tài khoản theo phương án chọn ở N1 (bỏ `dev`, `labcoach-k3` và 6 tài khoản `(không ghi)` tạo lẻ). Còn lại 2.059 tin.
- Chọn ngẫu nhiên 50 tin bằng `pandas.sample(50, random_state=50)` (xem `work/analysis/compute.py`). Danh sách mã tin nằm trong `work/analysis/samples.json`.
- Đọc cả 50 tin, ghi các kiểu nhu cầu thấy được, rồi gộp lại thành 7 nhãn dưới đây.
- Nhãn đề xuất cho từng tin trong 50 tin: `work/analysis/codebookB_50.csv` (chỉ có mã tin và nhãn).

Bộ B đo **mục đích** của tin, không đo mức chủ động (mức chủ động là việc của bộ A). Vì vậy một tin bấm nút trên slide vẫn có nhãn B, thường là `hieu_khai_niem`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Muốn biết một khái niệm, thuật ngữ hay một đoạn trong bài **là gì** | T00124 ("model là gì") | T01630 ("workflow nghĩa là gì") | Với `dao_sau_van_dung`: chỉ hỏi "là gì", "giải thích" thì là `hieu_khai_niem`. Hỏi so sánh, trường hợp biên, "nếu… thì", áp vào việc của mình thì là `dao_sau_van_dung` |
| `dao_sau_van_dung` | Muốn hiểu sâu hơn hoặc vận dụng: so sánh hai khái niệm, hỏi trường hợp biên, xin ví dụ theo ngữ cảnh riêng, kiểm một suy luận của mình | T01544 (so top-k, top-p với temperature) | T00149 (prompt ngắn có vi phạm nguyên tắc không) | Với `lam_bai`: nếu đang hỏi để chọn đáp án cho một câu hỏi trong app thì là `lam_bai` |
| `lam_bai` | Muốn làm xong một câu hỏi hay bài tập trong app: hỏi đáp án, kiểm đáp án, hỏi vì sao sai | T01220 (nút "Vì sao mình chọn sai câu này?") | T01926 (hỏi đáp án C có đúng không) | Với `thao_luan_voi_ban_hoc_ai`: trả lời câu hỏi ngược của bạn học AI không phải là làm bài, trừ khi đó là câu hỏi trắc nghiệm của app |
| `thao_luan_voi_ban_hoc_ai` | Đáp lại, tranh luận hay góp ý với lời của bạn học AI (Ducky, Naveen, Cụt, Dino) | T01005 (nêu hệ quả mất tiền, mất khách) | T00784 (giải thích tham số model cho bạn học AI) | Với `dao_sau_van_dung`: nếu trong lúc trả lời, người học quay sang **hỏi** điều mình chưa hiểu, thì xếp theo câu hỏi đó |
| `dieu_huong_noi_dung` | Muốn định hướng việc học: tóm tắt video, tìm đoạn giảng, hỏi hôm nay học gì, hỏi về lớp, khoá, tài khoản | T00237 (nhờ tóm tắt video) | T02068 (tìm đoạn giảng về một nội dung) | Với `hieu_khai_niem`: "tóm tắt bài" là điều hướng; "giải thích ý X trong bài" là hiểu khái niệm |
| `ngoai_pham_vi` | Không phục vụ việc học khoá này: kiến thức chung ngoài khoá, nhờ làm việc riêng, thử, dò hay phá trợ giảng, xúc phạm | T01965 (hỏi ngày lễ, ngoài khoá) | T00034 (đòi điền "báo cáo" theo khuôn, kiểu ra lệnh cho AI) | Với `hieu_khai_niem`: hỏi kiến thức AI ngoài slide (ví dụ microservice, T01519) vẫn tính `ngoai_pham_vi` nếu không nối được với bài |
| `khac` | Không đoán được nhu cầu: chào hỏi, một hai chữ, gõ nhầm | T00487 ("hello") | T00256 (chào, gõ sai chính tả) | Với `thao_luan_voi_ban_hoc_ai`: "Tôi không biết" khi trả lời bạn học AI vẫn là thảo luận (T00296) |

**Nhãn "khác" trong 50 tin:** 4/50 = **8%** (T00487, T00256, T01332, T00233), dưới ngưỡng 10%.

**Mỗi nhãn gợi ra việc gì cho đội sản phẩm:**

| Nhãn | Nếu nhãn này chiếm phần lớn thì nên… |
|---|---|
| `hieu_khai_niem` | Đoạn giảng hoặc slide đang thiếu định nghĩa: thêm chú giải ngay tại mốc video có nhiều câu hỏi |
| `dao_sau_van_dung` | Đây là nhu cầu sâu nhất: đầu tư cho Snoop trả lời theo ngữ cảnh và có ví dụ riêng |
| `lam_bai` | Kiểm xem Snoop có đưa thẳng đáp án không (rủi ro học vẹt), và câu hỏi nào gây sai nhiều |
| `thao_luan_voi_ban_hoc_ai` | Đo xem bạn học AI có kéo người học nêu ý hay chỉ làm họ phân tâm |
| `dieu_huong_noi_dung` | Cần tính năng tìm đoạn, tóm tắt bài, lịch học, không cần LLM tốn kém |
| `ngoai_pham_vi` | Rào chắn (guardrail) và cách từ chối khéo; theo dõi các lần thử phá |
| `khac` | Không làm gì, chỉ theo dõi tỷ lệ |
