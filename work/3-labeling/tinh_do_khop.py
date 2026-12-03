"""Tính độ khớp Chặng 3 sau khi hai người đã gắn tay xong trên data/hand_label_sheet.csv.

Chạy từ thư mục gốc repo:  python work/3-labeling/tinh_do_khop.py
- Chép mã tin + 3 cột nhãn + ghi chú sang work/3-labeling/hand-labels.csv (không chép chữ của người học).
- In độ khớp người 1 với người 2, model v1 (và v2 nếu có file) với nhãn chốt, bảng nhầm lẫn, các tin model sai.
"""
import csv, collections, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SHEET = os.path.join(ROOT, "data", "hand_label_sheet.csv")
HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]


def load_model(name):
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return {r["ma_tin"]: r["nhan_A"] for r in csv.DictReader(f)}


with open(SHEET, encoding="utf-8-sig") as f:
    sheet = list(csv.DictReader(f))
miss = [r["stt"] for r in sheet if not (r["nhan_nguoi_1"] and r["nhan_nguoi_2"] and r["nhan_chot"])]
if miss:
    sys.exit(f"Phiếu chưa điền đủ ở các dòng stt: {', '.join(miss)}")
bad = {r[c] for r in sheet for c in ("nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot")} - set(LABELS)
if bad:
    sys.exit(f"Nhãn không có trong bộ A: {bad}")

with open(os.path.join(HERE, "hand-labels.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot", "ghi_chu"])
    for r in sheet:
        w.writerow([r["stt"], r["ma_tin"], r["nhan_nguoi_1"], r["nhan_nguoi_2"], r["nhan_chot"], r["ghi_chu"]])

gold = {r["ma_tin"]: r["nhan_chot"] for r in sheet}
order = [r["ma_tin"] for r in sheet]
first15, last15 = order[:15], order[15:]


def agree(a, b, ids):
    k = sum(a[i] == b[i] for i in ids)
    return f"{k}/{len(ids)} = {k / len(ids):.0%}"


p1 = {r["ma_tin"]: r["nhan_nguoi_1"] for r in sheet}
p2 = {r["ma_tin"]: r["nhan_nguoi_2"] for r in sheet}
print("Người 1 với người 2:", agree(p1, p2, order))
print("Người 1 với nhãn chốt:", agree(p1, gold, order), "| Người 2 với nhãn chốt:", agree(p2, gold, order))
print("Lệch giữa hai người theo cặp nhãn:", collections.Counter(tuple(sorted((p1[i], p2[i]))) for i in order if p1[i] != p2[i]).most_common())

for name in ("model-v1-phieu30.csv", "model-v2-phieu30.csv"):
    m = load_model(name)
    if not m:
        print(f"\n({name} chưa có)")
        continue
    print(f"\n== {name}")
    print("  cả 30 tin:", agree(m, gold, order), "| 15 tin đầu:", agree(m, gold, first15), "| 15 tin sau:", agree(m, gold, last15))
    print("  bảng nhầm lẫn (hàng = nhãn chốt, cột = model):")
    print("  " + " | ".join(["chot\\model"] + LABELS))
    for g in LABELS:
        row = [sum(1 for i in order if gold[i] == g and m[i] == x) for x in LABELS]
        print("  " + " | ".join([g] + [str(x) for x in row]))
    print("  khớp theo từng nhãn chốt:")
    for g in LABELS:
        ids = [i for i in order if gold[i] == g]
        if ids:
            print(f"    {g}: {sum(m[i] == g for i in ids)}/{len(ids)}")
    print("  tin model gắn sai:", [(i, gold[i], m[i]) for i in order if gold[i] != m[i]])
