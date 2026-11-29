# -*- coding: utf-8 -*-
"""Nhúng lại dữ liệu trong data/du_lieu_ung_luong.json vào app/index.html.

Dùng sau khi bạn sinh lại dữ liệu bằng tools/gen_data.py để ứng dụng dùng bộ dữ liệu mới.
Chỉ thay khối `const DB=...;` trong index.html. Phần mã ứng dụng giữ nguyên.
Chạy:  py tools\\nhung_du_lieu_vao_app.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / "app" / "index.html"
DATA = ROOT / "data" / "du_lieu_ung_luong.json"

html = APP.read_text(encoding="utf-8")
i = html.index("const DB=")
j = html.index(";\n</script>", i)
cu = json.loads(html[i + len("const DB="):j])        # giữ lại danh sách tài khoản demo đang có
full = json.loads(DATA.read_text(encoding="utf-8"))

db = {k: v for k, v in full.items() if k != "tong_hop"}  # bảng tổng hợp chỉ dùng để đối chiếu
db["meta"] = {"ngay_du_lieu": full["meta"]["ngay_du_lieu"],
              "demo_notes": cu["meta"]["demo_notes"],
              "demo_ql": cu["meta"]["demo_ql"]}
for ma in list(db["meta"]["demo_notes"]) :
    assert any(e["ma_nv"] == ma for e in db["nhan_vien"]), f"Công nhân demo {ma} không còn trong dữ liệu mới"
for ma in db["meta"]["demo_ql"]:
    assert any(t["ma_tai_khoan"] == ma for t in db["tai_khoan_quan_tri"]), f"Tài khoản {ma} không còn trong dữ liệu mới"

js = json.dumps(db, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
APP.write_text(html[:i] + "const DB=" + js + html[j:], encoding="utf-8")
print("Đã nhúng dữ liệu vào", APP, f"({APP.stat().st_size / 1e6:.2f} MB)")
