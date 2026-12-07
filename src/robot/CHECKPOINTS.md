# Checkpoint Day 25 · K5 L3L4 · Track 4 · Nhánh Robot (3 giờ)

Chạy mọi lệnh từ bên trong `src/robot/`, trong `.venv` của lab. Lệnh chi tiết ở [README](README.md).

## 0:00–0:10 · Cài đặt

- Tạo `.venv`, cài `requirements.txt`.
- `python run_all.py check --mssv <MSSV>` in phiên bản Python, numpy và seed của bạn. Mọi TODO có nhãn `[todo]` là trạng thái đúng của bản đề.
- `python -m pytest -q`: test TODO báo `NotImplementedError`, test bonus `skip`.

## 0:10–0:40 · Tay máy và lưới · TODO 1–2

- `python -m pytest -k todo1` PASS. `python run_all.py arm --mssv 2xxxxxxx` báo `ok`.
- Tính tay được số nghiệm IK của điểm `(0,5; 0,2)` và vì sao hai nghiệm có `q2` trái dấu.
- `python -m pytest -k todo2` PASS. Tính được số ô một vật cản điểm chiếm khi làm phồng 0,25 m trên lưới 0,05 m.

## 0:40–1:25 · A*, RRT*, làm mượt · TODO 3–5

- `python -m pytest -k "todo3 or todo4 or todo5"` PASS.
- Giải thích được vì sao A* không được đi chéo khi một trong hai ô bên cạnh bị chặn.
- Chỉ ra được hai dòng làm RRT* khác RRT: chọn cha và nối lại.

## 1:25–2:00 · Pure pursuit, vòng kín · TODO 6–7 · TN A

- `python -m pytest -k "todo6 or todo7"` PASS. `python -m pytest -q`: mọi test TODO PASS.
- Đã ghi `predict A` có cơ chế, đã chạy `matrix`. Có `results/matrix.csv` với 60 dòng tuning và 5 dòng eval.
- Đọc được cặp (planner, `l_d`) được chọn và số đo trên seed eval.

## 2:00–2:15 · TN B · câu hỏi mở

- Đã ghi `predict B`, đã chạy `phase`. Có `results/phase.csv` với 210 dòng tuning và 30 dòng eval.
- Nhìn lưới tới đích `W × l_d`, viết nháp một quan hệ gần đúng cho ranh giới và một câu giải thích hình học.
- Bonus nếu còn thời gian: `phase --astar`, `noise`.

## 2:15–2:25 · Thảo luận diffusion planner

- Đọc [READING.md](../../docs/READING.md) mục 1. Ghi một câu trả lời ngắn vào nháp báo cáo.

## 2:25–3:00 · Báo cáo và kiểm tra

- Chép [mẫu Robot](../../report/individual/ROBOT-template.md) thành `report/individual/<MSSV>_<HoTen>.md` ở gốc repo. Điền hết các chỗ `<điền ...>` bằng số đo.
- Mọi câu so sánh có metric và điều kiện (`v_ref`, `l_d`, bề rộng).
- `python verify.py --rerun`: mọi mục PASS.
- Kiểm tra danh sách file theo [SUBMISSION.md](SUBMISSION.md).
