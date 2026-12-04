# Nhóm VuTuanDat

| | Họ tên | Mã học viên | GitHub |
|---|---|---|---|
| Người 1 | Vũ Tuấn Đạt | 2A202603744 | datkunal |
| Người 2 | — (làm một mình) | | |

**Làm một mình, không bắt cặp.** Đề là bài cặp 2 người, nên những bước đề tách cho hai người được làm như sau:

| Bước đề yêu cầu hai người | Cách làm ở bài này | Ảnh hưởng |
|---|---|---|
| Mỗi người tự dùng thử app (Chặng 1) | Một người dùng thử | Chỉ một góc nhìn về trải nghiệm |
| Gắn tay 30 tin riêng rồi so (Chặng 3) | Một bộ nhãn tay. `nhan_nguoi_2` để trống, `nhan_chot` là nhãn của Đạt sau khi tự soát | **Không có số khớp người với người**. Không tách được lỗi model với độ mơ hồ của bộ nhãn |
| Mỗi người đọc 2 pro user (Chặng 4) | Claude đọc cả 4 và gắn nhãn, Đạt soát lại | Phần đọc định tính dựa nhiều vào AI, đã ghi trong AI log |

## Ai làm phần nào

| Phần | Người làm chính | Người soát |
|---|---|---|
| Chặng 1 · Hiểu sản phẩm | Đạt dùng thử app và chụp ảnh. Claude đối chiếu dấu vết với data | Đạt |
| Chặng 2 · Bộ metric | Claude đề xuất, Đạt chốt | Đạt |
| Chặng 2 · Tính từ data, ngã rẽ | Claude viết `compute.py` theo luật, Đạt kiểm tay 10 cặp | Đạt |
| Chặng 2 · Dashboard | Claude dựng (`build_dashboard.py`) | Đạt |
| Chặng 3 · Gắn tay 30 tin | Đạt (không dùng AI) | — |
| Chặng 3 · Bộ nhãn B, chạy model, độ khớp | Claude (model gắn nhãn), Đạt chốt bộ nhãn B | Đạt |
| Chặng 4 · Phân nhóm, pro user | Claude tính nhóm, đọc 4 pro user | Đạt |
| Chặng 4 · Trả lời sếp | Claude nháp, Đạt chốt | Đạt |

Đạt phải bảo vệ được mọi phần, kể cả phần AI làm.
