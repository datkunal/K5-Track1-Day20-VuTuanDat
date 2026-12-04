# Kiểm tay 10 cặp người × video

Chọn ngẫu nhiên bằng `Pd.sample(10, random_state=20)` trong các cặp đã mở, có độ dài video (`compute.py`). Mỗi cặp liệt kê **mọi dòng** của cặp đó trong `04_video_events.csv`. Không có chữ người học.

**Cách làm:** đọc từng cặp, tự quyết "xem hết hay không" và ghi vì sao vào cột của bạn. **Chưa kéo xuống phần cuối** (kết quả luật) cho tới khi điền xong cả 10 cặp.

| # | Mã · video · độ dài | Bạn kết luận: xem hết? | Vì sao |
|---|---|---|---|
| 1 | HVCB560E · d02-r2-v04 · 185.5s | không | |
| 2 | HV539DFD · d05-r2-v01 · 288.9s | không | |
| 3 | HV702F6E · d09-r2-v04 · 230.7s | có | |
| 4 | HVFAD227 · d03-r2-v06 · 190.9s | có | |
| 5 | HV4F0E3E · d02-r2-v02 · 192.4s | không | |
| 6 | HVFF9D40 · d04-r3-v01 · 233.3s | không | |
| 7 | HV2FBEA3 · d14-r1-v06 · 252.4s | có | |
| 8 | HVDD0F67 · d01-r1-v01 · 343.8s | không | |
| 9 | HVB7E652 · d09-r2-v04 · 230.7s | có | |
| 10 | HV4BC9CA · d14-r1-v03 · 163.1s | có | |

## Dấu vết từng cặp

### #1 · HVCB560E · d02-r2-v04 · dài 185.5 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-27 12:42 | video_opened |  |  |  |

### #2 · HV539DFD · d05-r2-v01 · dài 288.9 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-12 09:16 | video_opened |  |  |  |
| 11-12 09:16 | video_segments_flushed | 0-19.5 | hidden |  |
| 11-12 09:16 | video_segments_flushed | 19.5-27.5 | pause |  |
| 11-12 09:17 | video_segments_flushed | 27.5-35.9 | pause |  |
| 11-12 09:17 | video_segments_flushed |  | hidden |  |
| 11-12 09:24 | video_segments_flushed | 35.9-69.1 | pause |  |
| 11-12 09:25 | video_segments_flushed |  | hidden |  |
| 11-12 09:31 | video_segments_flushed |  | hidden |  |
| 11-12 09:34 | video_segments_flushed |  | hidden |  |
| 11-12 09:37 | video_segments_flushed |  | hidden |  |
| 11-12 12:19 | video_segments_flushed |  | hidden |  |
| 11-12 13:39 | video_opened |  |  |  |
| 11-12 13:40 | video_segments_flushed |  | pause |  |
| 11-12 13:40 | video_segments_flushed |  | hidden |  |
| 11-12 14:39 | video_segments_flushed |  | hidden |  |
| 11-13 09:19 | video_opened |  |  |  |
| 11-13 09:19 | video_segments_flushed |  | hidden |  |

### #3 · HV702F6E · d09-r2-v04 · dài 230.7 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-18 19:38 | video_opened |  |  |  |
| 11-18 19:41 | video_segments_flushed | 0-162.6 | pause |  |
| 11-18 19:42 | video_segments_flushed | 162.6-230.7 | ended |  |
| 11-18 19:42 | video_ended |  |  |  |

### #4 · HVFAD227 · d03-r2-v06 · dài 190.9 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-10 17:32 | video_opened |  |  |  |
| 11-10 17:33 | video_seeked |  |  | 34.6->47.4 |
| 11-10 17:33 | video_seeked |  |  | 102.8->116.2 |
| 11-10 17:33 | video_segments_flushed | 0-34.6;47.4-102.8;116.2-190.9 | ended |  |
| 11-10 17:33 | video_ended |  |  |  |
| 11-12 08:51 | video_opened |  |  |  |
| 11-12 08:51 | video_seeked |  |  | 0.0->9.1 |
| 11-12 08:51 | video_seeked |  |  | 9.1->82.7 |
| 11-12 08:51 | video_segments_flushed | 82.7-190.9 | ended |  |
| 11-12 08:51 | video_ended |  |  |  |

### #5 · HV4F0E3E · d02-r2-v02 · dài 192.4 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-10 14:15 | video_opened |  |  |  |
| 11-10 14:15 | video_segments_flushed |  | hidden |  |

### #6 · HVFF9D40 · d04-r3-v01 · dài 233.3 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-27 17:33 | video_opened |  |  |  |

### #7 · HV2FBEA3 · d14-r1-v06 · dài 252.4 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-26 16:24 | video_opened |  |  |  |
| 11-26 16:26 | video_segments_flushed | 0-196.5 | pause |  |
| 11-26 16:27 | video_segments_flushed | 196.5-252.4 | ended |  |
| 11-26 16:27 | video_ended |  |  |  |

### #8 · HVDD0F67 · d01-r1-v01 · dài 343.8 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-08 22:04 | video_opened |  |  |  |
| 11-08 22:05 | video_segments_flushed | 0-24.1 | pause |  |
| 11-08 22:06 | video_segments_flushed | 24.1-59.8 | unmount |  |
| 11-09 09:16 | video_opened |  |  |  |
| 11-09 09:19 | video_segments_flushed |  | hidden |  |

### #9 · HVB7E652 · d09-r2-v04 · dài 230.7 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-17 07:11 | video_opened |  |  |  |
| 11-17 07:13 | video_segments_flushed | 0-84.3 | hidden |  |
| 11-17 07:13 | video_segments_flushed |  | hidden |  |
| 11-17 07:15 | video_segments_flushed | 84.3-162.6 | pause |  |
| 11-17 07:18 | video_segments_flushed | 162.6-230.7 | ended |  |
| 11-17 07:18 | video_ended |  |  |  |

### #10 · HV4BC9CA · d14-r1-v03 · dài 163.1 giây

| Thời điểm | Sự kiện | Đoạn đã phát (giây) | Lý do ghi | Tua |
|---|---|---|---|---|
| 11-30 09:52 | video_opened |  |  |  |
| 11-30 09:52 | video_seeked |  |  | 0.0->20.3 |
| 11-30 09:53 | video_seeked |  |  | 40.7->4.9 |
| 11-30 09:53 | video_seeked |  |  | 40.7->10.2 |
| 11-30 09:55 | video_seeked |  |  | 96.8->0.0 |
| 11-30 09:55 | video_segments_flushed | 20.3-40.7;4.9-40.7;10.2-96.8;0-20.3 | pause |  |
| 11-30 09:56 | video_seeked |  |  | 20.3->10.2 |
| 11-30 09:58 | video_segments_flushed | 10.2-124.6 | pause |  |
| 11-30 09:59 | video_segments_flushed | 124.6-141.6 | pause |  |
| 11-30 10:00 | video_segments_flushed | 141.6-163.1 | ended |  |
| 11-30 10:00 | video_ended |  |  |  |
| 11-30 10:01 | video_opened |  |  |  |
| 11-30 10:01 | video_segments_flushed |  | pause |  |

---

## Kết quả luật (chỉ xem SAU KHI đã tự kết luận)

Luật: phần đã phát, gộp đoạn trùng, ≥ 90% độ dài thì là xem hết.

| # | Phần đã phát (gộp trùng) | Luật: xem hết? | Có `video_ended`? |
|---|---|---|---|
| 1 | 0.0% | không | không |
| 2 | 23.9% | không | không |
| 3 | 100.0% | có | có |
| 4 | 93.3% | có | có |
| 5 | 0.0% | không | không |
| 6 | 0.0% | không | không |
| 7 | 100.0% | có | có |
| 8 | 17.4% | không | không |
| 9 | 100.0% | có | có |
| 10 | 100.0% | có | có |

**Khớp: 10 / 10**
