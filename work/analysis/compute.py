"""Tính toàn bộ số liệu cho lab ngày 20 (Chặng 1, 2, 4).

Chạy từ thư mục gốc repo:  python work/analysis/compute.py
Chỉ ĐỌC data/, không sửa. Đầu ra (chỉ số tổng hợp, không có chữ người học):
  work/analysis/results.json, work/analysis/*.csv (bảng tổng hợp), work/dashboard/*.png
Luật (ngã rẽ) được khai báo ở đầu file, đổi luật thì chạy lại.
"""
import sys, json, re, random
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[2]
D, OUT, DASH = ROOT / "data", ROOT / "work" / "analysis", ROOT / "work" / "dashboard"
OUT.mkdir(exist_ok=True); DASH.mkdir(exist_ok=True)
R = lambda f: pd.read_csv(D / f"{f}.csv", encoding="utf-8-sig")

# ============================ LUẬT (ngã rẽ) ============================
BATCH_DATES = {"2026-09-10", "2026-09-15", "2026-11-05"}   # ngày nhập danh sách lớp hàng loạt
WIN_START, WIN_END = "2026-10-07", "2026-11-30 23:59:59"   # khoảng MỌI file hành vi chính đều ghi (02 từ 25/09, 04 từ 06/10, 06 từ 07/10)
NB_LAUNCH = "2026-11-17"
DONE_THRESHOLD = 0.90          # "xem hết" = phần video đã phát (gộp đoạn trùng) >= 90% độ dài
ACT_WINDOW_DAYS = 7            # activation trong 7 ngày kể từ dấu vết đầu tiên
BTN_PATTERNS = [r"^\s*giải thích giúp mình đoạn này trong bài giảng", r"^\s*Vì sao mình chọn sai câu này\?\s*$"]
SEED = 20

# ============================ ĐỌC ============================
L = R("01_learners"); S = R("02_app_sessions"); VID = R("03_videos"); V = R("04_video_events")
C = R("05_tutor_chat"); M = R("06_ai_classmate_messages"); NE = R("07_notebook_entries"); NV = R("08_notebook_events")
_n04 = len(V); V = V.drop_duplicates().reset_index(drop=True)   # 78 dòng trùng hoàn toàn (76 flush, 2 opened) — AI đối chiếu bắt được
for d, col in [(S, "thoi_diem_vn"), (V, "thoi_diem_vn"), (C, "thoi_diem_vn"), (M, "thoi_diem_vn"), (NV, "thoi_diem_vn"), (NE, "tao_luc_vn")]:
    d["ts"] = pd.to_datetime(d[col]); d["date"] = d["ts"].dt.normalize()
L["tao"] = L.ngay_tao_tai_khoan.str[:10]
C["nut_that"] = C.cau_hoc_vien_viet.fillna("").str.contains("|".join(BTN_PATTERNS), case=False, regex=True)
# Luật 10 của bộ nhãn A: chép nguyên câu gợi ý trên slide cũng coi như bấm nút ("nghi chép").
# Tập câu gợi ý = phần trong ngoặc kép của các tin bấm nút bôi đen slide.
_norm = lambda s: re.sub(r'[\s\?\.!"“”]+', " ", str(s).lower()).strip()
SUGG = set(_norm(x) for x in C.cau_hoc_vien_viet.fillna("").str.extract(
    r'giải thích giúp mình đoạn này trong bài giảng:\s*"(.+?)"?\s*$', flags=re.I)[0].dropna())
C["chep_goi_y"] = ~C.nut_that & C.cau_hoc_vien_viet.map(lambda t: _norm(t) in SUGG)
C["bam_nut"] = C.nut_that | C.chep_goi_y
res = {}
res["dup_rows_04_dropped"] = _n04 - len(V)

# ============================ N1 · LỌC TÀI KHOẢN ============================
is_dev = L.nhom_lop.eq("dev"); is_coach = L.nhom_lop.eq("labcoach-k3"); is_blank = L.nhom_lop.str.contains("không ghi")
lone_blank = is_blank & ~L.tao.isin(BATCH_DATES)
FILTERS = {
    "A_chon": is_dev | is_coach | lone_blank,       # dev + coach + tài khoản (không ghi) tạo lẻ từng cái
    "B_bo_het_khong_ghi": is_dev | is_coach | is_blank,
    "C_chi_dev_coach": is_dev | is_coach,
    "D_khong_loc": pd.Series(False, index=L.index),
}
excl_ids = {k: set(L.ma_hv[m]) for k, m in FILTERS.items()}
res["N1_excluded_accounts"] = {k: len(v) for k, v in excl_ids.items()}
res["N1_lone_blank_ids"] = sorted(L.ma_hv[lone_blank])
REAL = set(L.ma_hv) - excl_ids["A_chon"]

# ============================ HOẠT ĐỘNG ============================
vf = V[V.su_kien == "video_segments_flushed"].dropna(subset=["cac_doan_da_xem"])
act_frames = [S[["ma_hv", "ts"]], V[["ma_hv", "ts"]], C[["ma_hv", "ts"]], NV[["ma_hv", "ts"]], NE[["ma_hv", "ts"]]]
ACT = pd.concat(act_frames); ACT["date"] = ACT.ts.dt.normalize()
in_win = lambda d: d[(d.ts >= WIN_START) & (d.ts <= WIN_END)]

# hoạt động HỌC (không tính đăng nhập trơn): phát video có đoạn, tin tự viết, viết/nhờ nhận xét sổ
learn_frames = [vf[["ma_hv", "ts"]], C[~C.bam_nut][["ma_hv", "ts"]],
                NV[NV.su_kien.isin(["so_hieu_bai_reviewed"])][["ma_hv", "ts"]], NE[["ma_hv", "ts"]]]
LEARN = pd.concat(learn_frames); LEARN["date"] = LEARN.ts.dt.normalize()

def active_set(excl, windowed=True, src=ACT):
    d = in_win(src) if windowed else src
    return set(d.ma_hv) - excl
# N2
res["N2"] = {
    "A_chon_cua_so_chung_07_10_den_30_11": len(active_set(excl_ids["A_chon"])),
    "B_moi_file_toan_bo_thoi_gian": len(active_set(excl_ids["A_chon"], windowed=False) | (set(M.ma_hv) - excl_ids["A_chon"])),
    "B2_toan_bo_khong_tinh_06": len(active_set(excl_ids["A_chon"], windowed=False)),
    "chat_only_no_session_any_time": len((set(C.ma_hv) - set(S.ma_hv) - set(V.ma_hv)) - excl_ids["A_chon"]),
    "chat_only_in_window": len((set(in_win(C).ma_hv) - set(in_win(S).ma_hv) - set(in_win(V).ma_hv)) - excl_ids["A_chon"]),
}
ACTIVE = active_set(excl_ids["A_chon"])
res["accounts_real"] = len(REAL)
res["accounts_never_used_real"] = len(REAL - set(ACT.ma_hv) - set(M.ma_hv))
grp = L.set_index("ma_hv").nhom_lop
res["active_by_group"] = grp[list(ACTIVE)].value_counts().to_dict()
res["accounts_by_group"] = L[L.ma_hv.isin(REAL)].nhom_lop.value_counts().to_dict()
# N1 tác động lên số chính
res["N1_impact"] = {k: {"active": len(active_set(ex)),
                        "chat_msgs_window": int(in_win(C)[~in_win(C).ma_hv.isin(ex)].shape[0])}
                    for k, ex in excl_ids.items()}

# ============================ N3 · XEM HẾT ============================
def parse(s):
    out = []
    for p in str(s).split(";"):
        if "-" in p:
            a, b = p.split("-")
            out.append((float(a), float(b)))
    return out
def union(segs):
    tot, cur = 0.0, None
    for a, b in sorted(segs):
        if cur is None: cur = [a, b]
        elif a <= cur[1]: cur[1] = max(cur[1], b)
        else: tot += cur[1] - cur[0]; cur = [a, b]
    return tot + (cur[1] - cur[0] if cur else 0.0), segs
dur = VID.set_index("video").do_dai_giay
rows, seg_store = [], {}
for (h, vid), g in vf.groupby(["ma_hv", "video"]):
    segs = [x for s in g.cac_doan_da_xem for x in parse(s)]
    u, _ = union(segs)
    seg_store[(h, vid)] = sorted(segs)
    rows.append((h, vid, sum(b - a for a, b in segs), u, g.ts.min()))
cov = pd.DataFrame(rows, columns=["ma_hv", "video", "sum_s", "union_s", "first_ts"])
opened = V[V.su_kien == "video_opened"].groupby(["ma_hv", "video"]).agg(opens=("ts", "size"), first_open=("ts", "min"))
ended = V[V.su_kien == "video_ended"].groupby(["ma_hv", "video"]).size().rename("ended")
P = opened.join(ended, how="left").join(cov.set_index(["ma_hv", "video"]), how="outer").reset_index()
# độ dài + ngày học lấy từ danh mục 03 cho MỌI cặp (kể cả cặp chỉ mở, chưa phát giây nào)
P = P.join(VID.set_index("video")[["do_dai_giay", "ngay_hoc"]], on="video")
P["p_union"] = P.union_s / P.do_dai_giay; P["p_sum"] = P.sum_s / P.do_dai_giay
P["ended"] = P.ended.fillna(0); P["opens"] = P.opens.fillna(0)
P["first"] = P[["first_open", "first_ts"]].min(axis=1)
P = P[P.ma_hv.isin(ACTIVE) & (P["first"] >= WIN_START)]
P["has_dur"] = P.do_dai_giay.notna()
P["done_union"] = P.p_union.fillna(0) >= DONE_THRESHOLD
P["done_sum"] = P.p_sum.fillna(0) >= DONE_THRESHOLD
P["done_ended"] = P.ended > 0
Pd = P[P.has_dur]
n_open_events = int(V[(V.su_kien == "video_opened") & V.ma_hv.isin(ACTIVE) & (V.ts >= WIN_START)].shape[0])
res["N3"] = {
    "pairs_opened_with_duration": int(len(Pd)),
    "pairs_opened_never_played": int(Pd.union_s.isna().sum()),
    "pairs_no_duration_excluded": int((~P.has_dur).sum()),
    "A_chon_union90_pairs": int(Pd.done_union.sum()), "A_chon_union90_rate": round(Pd.done_union.mean(), 4),
    "B_ended_event_pairs": int(Pd.done_ended.sum()), "B_ended_event_rate": round(Pd.done_ended.mean(), 4),
    "C_sum_no_dedupe90_pairs": int(Pd.done_sum.sum()), "C_sum_no_dedupe90_rate": round(Pd.done_sum.mean(), 4),
    "per_open_event_unit_denominator": n_open_events,
    "per_open_event_ended_rate": round(int(V[(V.su_kien == "video_ended") & V.ma_hv.isin(ACTIVE) & (V.ts >= WIN_START)].shape[0]) / n_open_events, 4),
    "ended_but_union_lt_90": int((Pd.done_ended & ~Pd.done_union).sum()),
    "ended_but_union_lt_50": int((Pd.done_ended & (Pd.p_union.fillna(0) < .5)).sum()),
    "union90_but_no_ended": int((~Pd.done_ended & Pd.done_union).sum()),
    "pairs_p_sum_over_100": int((Pd.p_sum > 1).sum()), "max_p_sum": round(float(Pd.p_sum.max()), 2),
    "thresholds_union": {str(t): round((Pd.p_union.fillna(0) >= t).mean(), 4) for t in [0.8, 0.9, 0.95]},
    "learners_with_1plus_done_union": int(Pd[Pd.done_union].ma_hv.nunique()),
    "learners_with_1plus_done_ended": int(Pd[Pd.done_ended].ma_hv.nunique()),
    "learners_opened_video": int(Pd.ma_hv.nunique()),
    "pct_active_with_1plus_done_union": round(Pd[Pd.done_union].ma_hv.nunique() / len(ACTIVE), 4),
}
# tua qua câu hỏi
sk = V[(V.su_kien == "video_seeked") & V.ma_hv.isin(ACTIVE) & (V.ts >= WIN_START)]
res["seek_past_question"] = {"seeks": int(len(sk)), "past_question": int(sk.tua_qua_cau_hoi.fillna(0).sum())}

# kiểm tay: 10 cặp ngẫu nhiên (cặp có độ dài)
rng = random.Random(SEED)
hc = Pd.sample(10, random_state=SEED)
hc_rows = []
for _, r in hc.iterrows():
    ev = V[(V.ma_hv == r.ma_hv) & (V.video == r.video)].sort_values("ts")
    hc_rows.append({"ma_hv": r.ma_hv, "video": r.video, "do_dai_giay": r.do_dai_giay,
                    "events": [(str(e.ts)[5:16], e.su_kien, None if pd.isna(e.cac_doan_da_xem) else e.cac_doan_da_xem,
                                None if pd.isna(e.ly_do_ghi) else e.ly_do_ghi,
                                None if pd.isna(e.tua_tu_giay) else f"{e.tua_tu_giay}->{e.tua_den_giay}") for e in ev.itertuples()],
                    "rule_p_union": round(float(r.p_union), 3) if pd.notna(r.p_union) else 0.0,
                    "rule_done": bool(r.done_union), "ended_event": bool(r.done_ended)})
json.dump(hc_rows, open(OUT / "handcheck_pairs.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)

# ============================ AI · dùng trợ giảng ============================
Cw = in_win(C)[in_win(C).ma_hv.isin(ACTIVE)]
Call = C[C.ma_hv.isin(REAL)]
res["AI"] = {
    "msgs_window": int(len(Cw)), "btn_msgs_window": int(Cw.bam_nut.sum()),
    "btn_real_window": int(Cw.nut_that.sum()), "copied_suggestion_window": int(Cw.chep_goi_y.sum()),
    "users_self_written_if_copies_counted": int(Cw[~Cw.nut_that].ma_hv.nunique()),
    "users_any_msg_window": int(Cw.ma_hv.nunique()),
    "users_self_written_window": int(Cw[~Cw.bam_nut].ma_hv.nunique()),
    "pct_active_any_msg": round(Cw.ma_hv.nunique() / len(ACTIVE), 4),
    "pct_active_self_written": round(Cw[~Cw.bam_nut].ma_hv.nunique() / len(ACTIVE), 4),
    "pct_all_real_accounts_any_msg_alltime": round(Call.ma_hv.nunique() / len(REAL), 4),
    "kieu": Cw.kieu.value_counts().to_dict(),
    "retry_in_exercise": {"in_exercise_msgs": int(Cw.dang_lam_bai.notna().sum()),
                          "retry_ge1": int((Cw.lan_hoi_thu_ve_cung_cau.fillna(0) >= 1).sum())},
    "latency_ms_p50_p90": [float(Cw.do_tre_ms.quantile(.5)), float(Cw.do_tre_ms.quantile(.9))],
}

# ============================ N4 · SỔ HIỂU BÀI ============================
nb_open = set(NV[NV.su_kien == "so_hieu_bai_opened"].ma_hv) & ACTIVE
nb_write = (set(NE.ma_hv) | set(NV[NV.su_kien == "so_hieu_bai_reviewed"].ma_hv)) & ACTIVE
active_since_launch = set(in_win(ACT)[in_win(ACT).ts >= NB_LAUNCH].ma_hv) & ACTIVE
nb_revise = set(NE[NE.so_lan_nho_nhan_xet >= 2].ma_hv) & ACTIVE
res["N4"] = {
    "openers": len(nb_open), "writers": len(nb_write), "revisers_2plus_reviews": len(nb_revise),
    "active_since_launch": len(active_since_launch), "active_window": len(ACTIVE), "real_accounts": len(REAL),
    "A_chon_writers_over_active_since_launch": round(len(nb_write) / len(active_since_launch), 4),
    "B_openers_over_active_since_launch": round(len(nb_open) / len(active_since_launch), 4),
    "C_writers_over_active_window": round(len(nb_write) / len(ACTIVE), 4),
    "D_writers_over_all_accounts": round(len(nb_write) / len(REAL), 4),
    "entries": int(NE.ma_hv.isin(ACTIVE).sum()),
    "entries_revised_2plus": int((NE[NE.ma_hv.isin(ACTIVE)].so_lan_nho_nhan_xet >= 2).sum()),
}

# ============================ N5 · QUAY LẠI ============================
ss = in_win(S)[in_win(S).ma_hv.isin(ACTIVE)]
sess_n = ss[ss.su_kien == "session_started"].groupby("ma_hv").size()
days_n = in_win(ACT)[in_win(ACT).ma_hv.isin(ACTIVE)].groupby("ma_hv").date.nunique()
learn_days = in_win(LEARN)[in_win(LEARN).ma_hv.isin(ACTIVE)].groupby("ma_hv").date.nunique()
res["N5"] = {
    "A_chon_returned_2plus_learning_days": int((learn_days >= 2).sum()),
    "A_rate": round((learn_days >= 2).sum() / len(ACTIVE), 4),
    "B_returned_2plus_sessions": int((sess_n >= 2).sum()), "B_rate": round((sess_n >= 2).sum() / len(ACTIVE), 4),
    "C_returned_2plus_any_active_days": int((days_n >= 2).sum()), "C_rate": round((days_n >= 2).sum() / len(ACTIVE), 4),
    "median_sessions": float(sess_n.median()), "median_learning_days": float(learn_days.median()),
    "users_with_no_session_row": int(len(ACTIVE - set(sess_n.index))),
}
# phiên dài bất thường: khoảng cách giữa session_started và hoạt động cuối trước session kế tiếp
res["sessions_per_user_max"] = int(sess_n.max())

# ============================ ACTIVATION + RETENTION (tuần) ============================
first = in_win(ACT)[in_win(ACT).ma_hv.isin(ACTIVE)].groupby("ma_hv").ts.min()
done_first = Pd[Pd.done_union].groupby("ma_hv")["first"].min()
A = pd.DataFrame({"start": first}).join(done_first.rename("done1"))
A["lag_days"] = (A.done1 - A.start).dt.total_seconds() / 86400
elig = A[A.start <= pd.Timestamp(WIN_END) - pd.Timedelta(days=ACT_WINDOW_DAYS)]
res["activation"] = {"eligible": int(len(elig)),
                     "activated_7d": int((elig.lag_days <= ACT_WINDOW_DAYS).sum()),
                     "rate": round((elig.lag_days <= ACT_WINDOW_DAYS).mean(), 4),
                     "alt_by_account_creation_note": "không dùng: 1.083 tài khoản tạo cùng 05/11"}
LW = in_win(LEARN)[in_win(LEARN).ma_hv.isin(ACTIVE)].copy()
LW["week"] = LW.ts.dt.to_period("W-SUN").dt.start_time
fw = LW.groupby("ma_hv").week.min()
wk = LW.groupby("ma_hv").week.apply(set)
last_full_cohort = pd.Timestamp("2026-11-16")
ret_rows = []
for w in sorted(fw.unique()):
    users = fw[fw == w].index
    row = {"cohort_week": str(w.date()), "n": len(users)}
    for k in (1, 2, 3):
        tw = w + pd.Timedelta(weeks=k)
        if tw + pd.Timedelta(days=6) <= pd.Timestamp("2026-11-29 23:59"):
            row[f"W{k}"] = round(sum(tw in wk[u] for u in users) / len(users), 3)
    ret_rows.append(row)
RET = pd.DataFrame(ret_rows); RET.to_csv(OUT / "retention_weekly.csv", index=False)
el = fw[fw <= last_full_cohort].index
res["retention_W1"] = {"denominator": int(len(el)),
                       "returned": int(sum((fw[u] + pd.Timedelta(weeks=1)) in wk[u] for u in el)),
                       }
res["retention_W1"]["rate"] = round(res["retention_W1"]["returned"] / res["retention_W1"]["denominator"], 4)
# so sánh N5: W1 nếu tính "quay lại" bằng mọi dấu vết (kể cả đăng nhập)
AW = in_win(ACT)[in_win(ACT).ma_hv.isin(ACTIVE)].copy(); AW["week"] = AW.ts.dt.to_period("W-SUN").dt.start_time
wk_any = AW.groupby("ma_hv").week.apply(set); fw_any = AW.groupby("ma_hv").week.min()
el2 = fw_any[fw_any <= last_full_cohort].index
res["retention_W1_any_trace"] = round(sum((fw_any[u] + pd.Timedelta(weeks=1)) in wk_any[u] for u in el2) / len(el2), 4)

# ============================ NORTH STAR ============================
self_c = Cw[~Cw.bam_nut]
proc = pd.concat([self_c[["ma_hv", "ngay_hoc", "ts"]],
                  NE[NE.ma_hv.isin(ACTIVE)][["ma_hv", "ngay_hoc", "ts"]]])
done_pairs = Pd[Pd.done_union][["ma_hv", "ngay_hoc", "first"]].rename(columns={"first": "ts"})
ns = done_pairs.merge(proc[["ma_hv", "ngay_hoc"]].drop_duplicates(), on=["ma_hv", "ngay_hoc"])
ns["week"] = ns.ts.dt.to_period("W-SUN").dt.start_time
NSW = ns.groupby("week").ma_hv.nunique()
actw = LW.groupby("week").ma_hv.nunique()
NS = pd.DataFrame({"north_star_learners": NSW, "learning_active": actw}).fillna(0).astype(int)
NS["share"] = (NS.north_star_learners / NS.learning_active).round(3)
NS.to_csv(OUT / "north_star_weekly.csv")
res["north_star_total_learners"] = int(ns.ma_hv.nunique())
res["north_star_weekly"] = {str(k.date()): v for k, v in NSW.to_dict().items()}

# ============================ CHẶNG 1 · nhịp ============================
VO = V[(V.su_kien == "video_opened") & V.ma_hv.isin(ACTIVE) & (V.ts >= WIN_START)].copy()
cur = VO[VO.ma_hv.map(grp) == "AI20K Level 3-4"]
mode_date = cur.groupby("ngay_hoc").date.agg(lambda x: x.value_counts().index[0])
cur = cur.join(mode_date.rename("peak"), on="ngay_hoc")
cur["lag"] = (cur.date - cur.peak).dt.days
share_peak = cur.groupby("ngay_hoc").apply(lambda g: round((g.lag.abs() <= 1).mean(), 3), include_groups=False)
res["cadence"] = {
    "peak_date_by_ngay_hoc_L34": {int(k): str(v.date()) for k, v in mode_date.items()},
    "share_opens_within_1day_of_peak": {int(k): float(v) for k, v in share_peak.items()},
    "overall_share_within_1day_of_peak": round((cur.lag.abs() <= 1).mean(), 3),
    "weekday_share": (VO.ts.dt.dayofweek.value_counts(normalize=True).sort_index().round(3)).to_dict(),
    "hour_top": VO.ts.dt.hour.value_counts().head(5).to_dict(),
    "median_learning_days_per_user": float(learn_days.median()),
    "devices": ss[ss.su_kien == "session_started"].thiet_bi.value_counts().to_dict(),
}
daily = in_win(LEARN)[in_win(LEARN).ma_hv.isin(ACTIVE)].groupby("date").ma_hv.nunique()
daily.to_csv(OUT / "daily_learning_users.csv")

# ============================ PHẦN B · biểu đồ ============================
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE, GREY = "#2a6fdb", "#e8833a", "#9aa5b1"
# B1 video drop-off
xs = np.arange(0, 101, 2)
alive = []
Pc = Pd[Pd.union_s.notna()]
for x in xs:
    cnt = 0
    for r in Pc.itertuples():
        pos = r.do_dai_giay * x / 100
        if any(a <= pos <= b for a, b in seg_store[(r.ma_hv, r.video)]): cnt += 1
    alive.append(cnt)
alive = np.array(alive)
fig, ax = plt.subplots(figsize=(6.2, 3.2))
ax.plot(xs, alive / len(Pc) * 100, color=BLUE, lw=2)
ax.set_xlabel("vị trí trong video (% độ dài)"); ax.set_ylabel("% cặp người×video đã phát tới mốc")
ax.set_title(f"Video: người học rời ở đâu (n = {len(Pc)} cặp có phát)", fontsize=10)
ax.set_ylim(0, 100); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(DASH / "b1_video_dropoff.png", dpi=150); plt.close(fig)
res["dropoff"] = {str(x): round(a / len(Pc), 3) for x, a in zip(xs, alive) if x % 10 == 0}
# B1b: theo ngày học, tỉ lệ xem hết
by_day = Pd.groupby("ngay_hoc").agg(pairs=("done_union", "size"), done=("done_union", "mean")).reset_index()
by_day.to_csv(OUT / "video_done_by_day.csv", index=False)
# B2 AI: vị trí hỏi
cw = Cw.dropna(subset=["vi_tri_trong_video_giay"])
fig, ax = plt.subplots(figsize=(6.2, 3.4))
for flag, col, lab in [(True, GREY, "bấm nút (app tự điền)"), (False, ORANGE, "tự viết")]:
    d = cw[cw.bam_nut == flag]
    ax.scatter(d.vi_tri_trong_video_giay / 60, d.ngay_hoc + (0.15 if flag else -0.15), s=9, alpha=.45, color=col, label=f"{lab} ({len(d)})")
ax.set_xlabel("vị trí trong video khi gửi tin (phút)"); ax.set_ylabel("ngày học")
ax.set_title("Trợ giảng AI: hỏi ở đoạn nào của bài", fontsize=10); ax.legend(fontsize=8, loc="upper right"); ax.grid(alpha=.25)
fig.tight_layout(); fig.savefig(DASH / "b2_ai_where.png", dpi=150); plt.close(fig)
# B3 notebook daily
NVw = NV[NV.ma_hv.isin(ACTIVE)]
days_nb = pd.date_range(NB_LAUNCH, "2026-11-30")
op = NVw[NVw.su_kien == "so_hieu_bai_opened"].groupby("date").ma_hv.nunique().reindex(days_nb, fill_value=0)
wr = NVw[NVw.su_kien == "so_hieu_bai_reviewed"].groupby("date").ma_hv.nunique().reindex(days_nb, fill_value=0)
rv = NVw[(NVw.su_kien == "so_hieu_bai_reviewed") & (NVw.lan_nho_nhan_xet >= 2)].groupby("date").ma_hv.nunique().reindex(days_nb, fill_value=0)
fig, ax = plt.subplots(figsize=(6.2, 3.2))
ax.plot(days_nb, op, marker="o", color=GREY, label="mở sổ"); ax.plot(days_nb, wr, marker="o", color=BLUE, label="viết + nhờ nhận xét")
ax.plot(days_nb, rv, marker="o", color=ORANGE, label="viết lại sau nhận xét (lần ≥2)")
ax.set_title("Sổ hiểu bài từ 17/11: số người mỗi ngày", fontsize=10); ax.legend(fontsize=8); ax.grid(alpha=.25)
ax.tick_params(axis="x", rotation=45, labelsize=8); fig.tight_layout(); fig.savefig(DASH / "b3_notebook.png", dpi=150); plt.close(fig)
res["notebook_daily"] = {"open": op.to_dict(), "write": wr.to_dict(), "revise": rv.to_dict()}
res["notebook_daily"] = {k: {str(d.date()): int(n) for d, n in v.items()} for k, v in res["notebook_daily"].items()}
# A: hoạt động học theo ngày
fig, ax = plt.subplots(figsize=(6.2, 2.6))
ax.bar(daily.index, daily.values, color=BLUE, width=.8); ax.axvline(pd.Timestamp(NB_LAUNCH), color=ORANGE, ls="--", lw=1)
ax.text(pd.Timestamp(NB_LAUNCH), daily.max() * .9, " Sổ hiểu bài ra mắt", color=ORANGE, fontsize=8)
ax.set_title("Số người có hoạt động học mỗi ngày (07/10–30/11)", fontsize=10); ax.tick_params(axis="x", rotation=45, labelsize=8)
fig.tight_layout(); fig.savefig(DASH / "a_daily.png", dpi=150); plt.close(fig)

# ============================ CHẶNG 4 · PHÂN NHÓM ============================
U = pd.DataFrame(index=sorted(ACTIVE))
U["nhom_lop"] = grp
U["learn_days"] = learn_days.reindex(U.index).fillna(0).astype(int)
U["videos_done"] = Pd[Pd.done_union].groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["videos_opened"] = Pd.groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["self_msgs"] = Cw[~Cw.bam_nut & Cw.kieu.eq("question")].groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["replies_ai_classmate"] = Cw[Cw.kieu.isin(["reply", "mention"])].groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["btn_msgs"] = Cw[Cw.bam_nut].groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["nb_entries"] = NE[NE.ma_hv.isin(ACTIVE)].groupby("ma_hv").size().reindex(U.index).fillna(0).astype(int)
U["proactive"] = U.self_msgs + U.replies_ai_classmate
def seg(r):
    if r.learn_days <= 2: return "1 Ghé qua"
    if r.proactive >= 5 or r.nb_entries >= 1: return "3 Học chủ động"
    return "2 Học đều"
U["segment"] = U.apply(seg, axis=1)
SEG = U.groupby("segment").agg(n=("learn_days", "size"), learn_days_med=("learn_days", "median"),
                               videos_done_med=("videos_done", "median"), videos_done_mean=("videos_done", "mean"),
                               done_rate=("videos_done", "sum"), opened=("videos_opened", "sum"),
                               self_msgs_mean=("self_msgs", "mean"), replies_mean=("replies_ai_classmate", "mean"),
                               btn_mean=("btn_msgs", "mean"), nb_users=("nb_entries", lambda x: int((x > 0).sum())))
SEG["done_rate"] = (SEG.done_rate / SEG.opened).round(3); SEG["pct"] = (SEG.n / len(U)).round(3)
SEG.to_csv(OUT / "segments.csv")
res["segments"] = SEG.round(2).reset_index().to_dict(orient="records")
res["segments_by_group"] = pd.crosstab(U.segment, U.nhom_lop).to_dict()
U.to_csv(OUT / "user_features.csv")  # chỉ số đếm theo mã giả, không có chữ
pro = U[U.segment == "3 Học chủ động"].sort_values(["proactive", "learn_days"], ascending=False)
res["pro_top10"] = pro.head(10)[["nhom_lop", "learn_days", "videos_done", "self_msgs", "replies_ai_classmate", "btn_msgs", "nb_entries"]].reset_index().to_dict(orient="records")
fig, ax = plt.subplots(figsize=(6.2, 3.0))
names = [s[2:] for s in SEG.index]
ax.bar(names, SEG.n, color=[GREY, BLUE, ORANGE])
for i, (n, p) in enumerate(zip(SEG.n, SEG.pct)): ax.text(i, n, f"{n} ({p:.0%})", ha="center", va="bottom", fontsize=9)
ax.set_title(f"Phân nhóm người học hoạt động (n = {len(U)})", fontsize=10)
fig.tight_layout(); fig.savefig(DASH / "c_segments.png", dpi=150); plt.close(fig)

# ============================ KIỂM GIẢ THUYẾT H1 ============================
# H1: người tự viết >=1 tin cho AI TRONG TUẦN ĐẦU hoạt động thì quay lại tuần sau (W1) nhiều hơn.
# Đo AI ở tuần đầu (trước kỳ đo) để tránh đếm ngược: ai ở lâu thì tất nhiên có nhiều dịp nhắn AI hơn.
selfw = Cw[~Cw.bam_nut].copy(); selfw["week"] = selfw.ts.dt.to_period("W-SUN").dt.start_time
h1 = []
for u in el:
    w0 = fw[u]
    ai0 = bool(((selfw.ma_hv == u) & (selfw.week == w0)).any())
    vid0 = int(((Pd.ma_hv == u) & Pd.done_union & (Pd["first"].dt.to_period("W-SUN").dt.start_time == w0)).sum())
    h1.append((u, ai0, vid0 >= 1, (w0 + pd.Timedelta(weeks=1)) in wk[u]))
H1 = pd.DataFrame(h1, columns=["ma_hv", "ai_week0", "done_video_week0", "ret_W1"])
res["H1"] = {
    "by_ai_week0": H1.groupby("ai_week0").ret_W1.agg(["size", "mean"]).round(3).reset_index().to_dict(orient="records"),
    "by_ai_week0_among_video_doers": H1[H1.done_video_week0].groupby("ai_week0").ret_W1.agg(["size", "mean"]).round(3).reset_index().to_dict(orient="records"),
}
seg_done = U.assign(rate=U.videos_done / U.videos_opened.replace(0, np.nan)).groupby("segment").rate.median().round(3).to_dict()
res["H1_done_rate_median_by_segment"] = seg_done

# ============================ NHÃN (Chặng 3) cho dashboard ============================
lab_path = ROOT / "work" / "3-labeling" / "labels.csv"
if lab_path.exists():
    LB = pd.read_csv(lab_path)
    orderA = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
    cnt = LB.nhan_A.value_counts().reindex(orderA, fill_value=0)
    res["labelsA_sample300"] = cnt.to_dict(); res["labelsB_sample300"] = LB.nhan_B.value_counts().to_dict()
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    cols = [GREY, GREY, "#c3cad3", "#9cc3f0", BLUE, ORANGE, "#b8541c"]
    ax.barh(orderA[::-1], (cnt / cnt.sum() * 100)[::-1], color=cols[::-1])
    for i, v in enumerate((cnt / cnt.sum() * 100)[::-1]): ax.text(v + .5, i, f"{v:.0f}%", va="center", fontsize=8)
    ax.set_title("Trợ giảng AI: mức chủ động của tin (mẫu 300 tin, nhãn A)", fontsize=10); ax.set_xlabel("% số tin")
    fig.tight_layout(); fig.savefig(DASH / "b2b_ai_levels.png", dpi=150); plt.close(fig)

# ============================ MẪU TIN CHO CHẶNG 3 ============================
pool = C[C.ma_hv.isin(REAL)]
s50 = pool.sample(50, random_state=50).ma_tin.tolist()
hand = pd.read_csv(D / "hand_label_sheet.csv", encoding="utf-8-sig").ma_tin.tolist()
s300 = pool.sample(300, random_state=300).ma_tin.tolist()
json.dump({"codebookB_sample50_seed50": s50, "model_sample300_seed300": s300, "hand30": hand,
           "pool_size": int(len(pool)), "overlap_300_hand": len(set(s300) & set(hand))},
          open(OUT / "samples.json", "w"), indent=1)

json.dump(res, open(OUT / "results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
