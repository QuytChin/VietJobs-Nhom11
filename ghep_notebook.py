"""Ghép các phần theo thứ tự gốc. Không chạy mã trong notebook."""
from pathlib import Path
import json
import shutil

root = Path(__file__).resolve().parent
folders = ["01_du_lieu", "02_thuat_toan", "03_danh_gia_demo"]
pieces = [root / f / (f + ".ipynb") for f in folders]
demo = root / folders[2]
assets = [root / folders[0] / name for name in (
    "VietJobs_IT.csv", "requirements.txt", "ThieuDuLieu.csv", "PhanBo.png"
)]
# Bản ghép đặt các tệp cạnh notebook để chạy được cả trên Colab.
for folder, names in {
    "demo": ("VietJobs_IT.html", "VietJobs_IT.json", "doc_anh.py"),
    "ket_qua": ("IT_DanhGia.csv", "TimThamSo.csv", "DanhGia5Luot.csv", "ChiSoTungLop.csv"),
    "kiem_thu": ("KiemThu.csv", "KiemThu.json", "kiem_thu.js", "kiem_thu_anh.py",
                 "kiem_thu_luong_anh.js", "mau_ocr.jpg"),
}.items():
    assets.extend(demo / folder / name for name in names)
assets.append(demo / "Bao_Cao_VietJobs_Nhom11.docx")
guide = demo / "HUONG_DAN_CHAY.txt"
missing = [str(p.relative_to(root)) for p in pieces + assets + [guide] if not p.is_file()]
if missing:
    raise SystemExit("Thiếu tệp trong kho. " + ", ".join(missing))
books = [json.loads(p.read_text(encoding="utf-8")) for p in pieces]
book = dict(books[0])
book["cells"] = [cell for b in books for cell in b["cells"]]
ids = [c["id"] for c in book["cells"] if "id" in c]
if len(ids) != len(set(ids)):
    raise SystemExit("Các ô bị trùng ID. Kiểm tra lại phần đã sao chép.")
dest = root / "DACKHM"
dest.mkdir(exist_ok=True)
for path in assets:
    shutil.copy2(path, dest / path.name)
(dest / "VietJobs_IT.ipynb").write_text(json.dumps(book,ensure_ascii=False,indent=1),encoding="utf-8")
shutil.copy2(guide, dest / "README.txt")
print("Đã ghép", len(book["cells"]), "ô. Mở DACKHM/VietJobs_IT.ipynb để chạy toàn bộ.")
