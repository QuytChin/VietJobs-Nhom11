"""Ghép các phần theo thứ tự gốc. Không chạy mã trong notebook."""
from pathlib import Path
import json
import shutil

root = Path(__file__).resolve().parent
folders = ["01_du_lieu", "02_thuat_toan", "03_danh_gia_demo"]
pieces = [root / f / (f + ".ipynb") for f in folders]
assets = [root / folders[0] / "VietJobs_IT.csv", root / folders[0] / "requirements.txt"]
assets += [root / folders[2] / f for f in ("VietJobs_IT.html","VietJobs_IT.json","IT_DanhGia.csv")]
assets += [root / folders[0] / f for f in ('ThieuDuLieu.csv','PhanBo.png')]
assets += [root / folders[2] / f for f in ['TimThamSo.csv', 'DanhGia5Luot.csv', 'ChiSoTungLop.csv', 'KiemThu.csv', 'KiemThu.json', 'KiemThuJS.json', 'kiem_thu.js']]
assets += [root / folders[2] / f for f in ("doc_anh.py", "kiem_thu_anh.py", "kiem_thu_luong_anh.js", "mau_ocr.jpg")]
missing = [str(p.relative_to(root)) for p in pieces + assets if not p.is_file()]
if missing:
    raise SystemExit("Thiếu tệp. Hãy ghép đủ 3 nhánh trước. " + ", ".join(missing))
books = [json.loads(p.read_text(encoding="utf-8")) for p in pieces]
book = dict(books[0])
book["cells"] = [cell for b in books for cell in b["cells"]]
ids = [c["id"] for c in book["cells"] if "id" in c]
if len(ids) != len(set(ids)):
    raise SystemExit("Các ô bị trùng ID. Kiểm tra lại phần đã sao chép.")
dest = root / "DACKHM"
dest.mkdir(exist_ok=True)
for path in assets + list((root / folders[2]).glob("*.docx")):
    shutil.copy2(path, dest / path.name)
(dest / "VietJobs_IT.ipynb").write_text(json.dumps(book,ensure_ascii=False,indent=1),encoding="utf-8")
shutil.copy2(root / folders[2] / "HUONG_DAN_CHAY.txt",dest / "README.txt")
print("Đã ghép", len(book["cells"]), "ô. Mở DACKHM/VietJobs_IT.ipynb để chạy toàn bộ.")
