"""Dựng work/dashboard/dashboard.html từ results.json + ảnh biểu đồ (chỉ số tổng hợp, không có chữ người học).
Chạy: python work/analysis/build_dashboard.py   (sau compute.py)"""
import json, base64, sys
from pathlib import Path
import pandas as pd
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
A, D = ROOT / "work" / "analysis", ROOT / "work" / "dashboard"
r = json.load(open(A / "results.json", encoding="utf-8"))
NS = pd.read_csv(A / "north_star_weekly.csv"); RET = pd.read_csv(A / "retention_weekly.csv"); SEG = pd.read_csv(A / "segments.csv")
img = lambda n: "data:image/png;base64," + base64.b64encode((D / n).read_bytes()).decode()
pct = lambda x: f"{x*100:.1f}%".replace(".", ",")
ns = NS.set_index("week")
ret = RET.set_index("cohort_week")
n3, n4, ai, act, w1 = r["N3"], r["N4"], r["AI"], r["activation"], r["retention_W1"]

cards = [
    ("Activation 7 ngày", pct(act["rate"]), "outcome (gần)",
     "Xem hết (≥90% phần đã phát, gộp đoạn trùng) ít nhất 1 video trong 7 ngày kể từ dấu vết đầu tiên",
     f"{act['activated_7d']} / {act['eligible']} người học có dấu vết đầu tiên trước 24/11",
     "Mốc bắt đầu = dấu vết đầu tiên, không phải ngày tạo tài khoản (1.083 tài khoản tạo cùng 05/11)"),
    ("Quay lại tuần sau (W1)", pct(w1["rate"]), "outcome",
     "Có hoạt động HỌC (phát video, tự viết cho AI, viết sổ) trong tuần ngay sau tuần đầu hoạt động",
     f"{w1['returned']} / {w1['denominator']} người có tuần đầu từ 05/10 đến 16/11",
     f"Nhóm bắt đầu tuần 09/11: {pct(ret.loc['2026-11-09','W1'])} · tuần 16/11: {pct(ret.loc['2026-11-16','W1'])} · khoá cũ tuần 12/10: {pct(ret.loc['2026-10-12','W1'])}"),
    ("North Star · người học có buổi học được xử lý", f"{int(ns.loc['2026-11-09','north_star_learners'])} → {int(ns.loc['2026-11-23','north_star_learners'])}", "outcome (gần)",
     "Số người trong tuần có ≥1 ngày học vừa xem hết ≥1 video, vừa tự xử lý ý (tự viết cho AI, không tính bấm nút, hoặc viết sổ) cho cùng ngày học đó",
     f"Tuần 09/11 → 23/11. Tỷ lệ trên người có hoạt động học trong tuần: {pct(ns.loc['2026-11-09','share'])} → {pct(ns.loc['2026-11-23','share'])}",
     f"Tổng cả kỳ: {r['north_star_total_learners']} người"),
    ("Xem hết video", pct(n3["A_chon_union90_rate"]), "output",
     "Cặp người × video đã mở có phần đã phát (gộp đoạn trùng) ≥ 90% độ dài",
     f"{n3['A_chon_union90_pairs']} / {n3['pairs_opened_with_duration']} cặp đã mở (bỏ {n3['pairs_no_duration_excluded']} cặp video không có độ dài)",
     f"Theo sự kiện video_ended: {pct(n3['B_ended_event_rate'])} · theo từng lượt mở: {pct(n3['per_open_event_ended_rate'])}"),
    ("Dùng trợ giảng AI (tự viết)", pct(ai["pct_active_self_written"]), "output",
     "Có ≥1 tin tự viết cho AI. KHÔNG tính tin bấm nút và tin chép nguyên câu gợi ý slide",
     f"{ai['users_self_written_window']} / 590 người học hoạt động 07/10–30/11",
     f"Tính cả tin bấm nút: {pct(ai['pct_active_any_msg'])}. Tin đào sâu + nêu ý riêng: 15% mẫu 300 tin. Canh chừng: {ai['retry_in_exercise']['retry_ge1']}/{ai['retry_in_exercise']['in_exercise_msgs']} tin lúc làm bài là hỏi lại"),
    ("Sổ hiểu bài · viết ≥1 ý", pct(n4["A_chon_writers_over_active_since_launch"]), "outcome (gần)",
     "Viết ít nhất 1 ý và nhờ Snoop nhận xét (mở tab sổ thôi thì không tính)",
     f"{n4['writers']} / {n4['active_since_launch']} người hoạt động từ 17/11 (ngày ra mắt)",
     f"Mở tab: {n4['openers']} người ({pct(n4['B_openers_over_active_since_launch'])}). Viết lại sau nhận xét: {n4['revisers_2plus_reviews']} người"),
]
card_html = "".join(f"""<div class="card"><div class="k">{t}</div><div class="v">{v}</div><div class="tag">{tag}</div>
<div class="d"><b>Định nghĩa:</b> {d}</div><div class="d"><b>Mẫu số:</b> {den}</div><div class="d cmp"><b>So với:</b> {cmp}</div></div>"""
                    for t, v, tag, d, den, cmp in cards)
seg_rows = "".join(f"<tr><td>{s.segment[2:]}</td><td>{s.n} ({s.pct:.0%})</td><td>{s.learn_days_med:.0f}</td><td>{s.videos_done_med:.0f} · {s.done_rate:.0%}</td><td>{s.self_msgs_mean:.1f} · {s.replies_mean:.1f}</td><td>{s.btn_mean:.1f}</td><td>{int(s.nb_users)}</td></tr>" for s in SEG.itertuples())
html = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Preclass · Dashboard lab 20</title>
<style>
body{{font-family:Segoe UI,system-ui,sans-serif;margin:0;background:#f4f6f8;color:#1d2327}}
.wrap{{max-width:1280px;margin:0 auto;padding:22px}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:17px;margin:26px 0 10px;border-bottom:2px solid #dde3e6;padding-bottom:4px}}
.sub{{color:#5d6870;font-size:13px}}
.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.card{{background:#fff;border-radius:10px;padding:12px 14px;box-shadow:0 1px 2px rgba(0,0,0,.06)}}
.k{{font-weight:600;font-size:14px}} .v{{font-size:30px;font-weight:800;color:#2a6fdb;margin:2px 0}}
.tag{{display:inline-block;font-size:11px;background:#eef3fb;color:#2a6fdb;border-radius:10px;padding:1px 8px;margin-bottom:4px}}
.d{{font-size:12px;color:#38434a;margin-top:3px}} .cmp{{color:#5d6870}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.panel{{background:#fff;border-radius:10px;padding:10px 12px}} .panel img{{width:100%}}
.q{{font-size:13px;font-weight:600;margin-bottom:4px}} .note{{font-size:12px;color:#5d6870;margin-top:4px}}
table{{border-collapse:collapse;width:100%;font-size:13px;background:#fff}} td,th{{border:1px solid #dde3e6;padding:5px 8px;text-align:left}}
</style></head><body><div class="wrap">
<h1>Preclass · Người học có hiểu bài trước buổi lớp không, AI có đáng đầu tư tiếp không?</h1>
<div class="sub">Data 07/10–30/11/2026 (khoảng mọi file hành vi chính đều ghi). Đã lọc: dev (5), labcoach-k3 (21), 6 tài khoản "(không ghi)" tạo lẻ. 590 người học hoạt động / 2.083 tài khoản thật (1.405 tài khoản chưa từng có dấu vết).</div>
<h2>A. Tổng quan (6 thẻ)</h2><div class="cards">{card_html}</div>
<h2>B. Theo tính năng</h2><div class="grid2">
<div class="panel"><div class="q">Video: người học rời video ở đâu?</div><img src="{img('b1_video_dropoff.png')}">
<div class="note">Tụt mạnh nhất ở 10% đầu video ({pct(1-r['dropoff']['10'])} cặp dừng trước mốc 10%), sau đó giảm đều. {pct(r['dropoff']['100'])} cặp phát tới giây cuối.</div></div>
<div class="panel"><div class="q">Trợ giảng AI: người học hỏi ở đoạn nào, ngày học nào?</div><img src="{img('b2_ai_where.png')}">
<div class="note">Mỗi chấm là 1 tin. Dồn ở ngày học 1–8 và ở vài phút đầu video. Tin bấm nút (xám) chiếm {ai['btn_msgs_window']}/{ai['msgs_window']} tin.</div></div>
<div class="panel"><div class="q">Trợ giảng AI: tin của người học chủ động tới mức nào?</div><img src="{img('b2b_ai_levels.png')}">
<div class="note">Nhãn model (Claude Opus 5.5) trên mẫu ngẫu nhiên 300 tin. Độ khớp với nhãn tay: xem 3-labeling/agreement.md.</div></div>
<div class="panel"><div class="q">Sổ hiểu bài: từ 17/11, bao nhiêu người mở, viết, viết lại?</div><img src="{img('b3_notebook.png')}">
<div class="note">Đỉnh 27/11. Mở tab ≠ dùng: {n4['openers']} người mở, {n4['writers']} người viết, {n4['revisers_2plus_reviews']} người viết lại sau nhận xét.</div></div>
</div>
<h2>C. Phân nhóm người dùng</h2><div class="grid2">
<div class="panel"><div class="q">Người học hoạt động chia thành những nhóm nào?</div><img src="{img('c_segments.png')}"></div>
<div class="panel"><div class="q">Các nhóm dùng ba tính năng khác nhau thế nào?</div>
<table><tr><th>Nhóm</th><th>Số người</th><th>Ngày học (trung vị)</th><th>Video xem hết (trung vị · tỷ lệ trên đã mở)</th><th>Tin tự hỏi · trả lời bạn học AI (TB)</th><th>Tin bấm nút (TB)</th><th>Người viết sổ</th></tr>{seg_rows}</table>
<div class="note">Định nghĩa: Ghé qua = ≤2 ngày học. Học chủ động = ≥3 ngày học VÀ (≥5 tin tự viết/trả lời bạn học AI HOẶC ≥1 ý trong sổ). Học đều = ≥3 ngày học, còn lại. Cột video không dùng để chia nhóm.</div></div>
</div></div></body></html>"""
(D / "dashboard.html").write_text(html, encoding="utf-8")
print("ok", len(html))
