# Checkpoint Day 25 · K5 L3L4 · Track 4 · Nhánh AV (3 giờ)

Chạy mọi lệnh từ bên trong `src/av/`, trong `.venv` của lab. Lệnh chi tiết ở [README](README.md).

## 0:00–0:10 · Cài đặt

- Tạo `.venv`, cài `requirements.txt`.
- `python run_lab.py check --mssv <MSSV>` in phiên bản Python và numpy. Mọi TODO có nhãn `[todo]` là trạng thái đúng của bản đề.
- `python -m pytest -q`: test TODO báo `NotImplementedError`, test bonus `skip`.

## 0:10–0:45 · Xe đạp và đỗ xe · TODO 1–2 · TN C

- `python -m pytest -k todo1` PASS. Tính tay được bán kính quay ở `δ_max = 0,55 rad` .
- `python -m pytest -k todo2` PASS.
- Đã ghi `predict C`, đã chạy `park`. Có `results/parking.csv` với 3 dòng.

## 0:45–1:30 · Đổi làn, PID, luật lái · TODO 3–6 · TN A

- `python -m pytest -k "todo3 or todo4 or todo5 or todo6"` PASS.
- Giải thích được vì sao `min_duration` trả về đúng một trong hai giới hạn (gia tốc ngang hoặc jerk ngang).
- Đã ghi `predict A` có cơ chế, đã chạy `sweep-delay`. Có `results/delay_sweep.csv` với 24 dòng (45 dòng nếu có `--mpc`).
- Tính được quãng `v·τ` ở ít nhất một cặp (tốc độ, mức trễ) của TN A và so nó với khoảng cách hình học của từng luật lái.

## 1:30–2:15 · Controller · TODO 7 · TN B

- `python -m pytest -k todo7` PASS. `python -m pytest -q`: mọi test TODO PASS.
- Đã ghi `predict B`, đã chạy `tune` rồi `eval`. Có `results/tune.csv` (36 dòng) và `results/eval.csv` (16 dòng, 32 nếu có `--safety`).
- Đọc được `eval.quality` trong `results.json`: hoàn thành bao nhiêu seed ở trễ 0, đạt ngưỡng nào.
- Bonus nếu còn thời gian: `sweep-delay --mpc`, `eval --safety`, `tier --eval-code ...`.

## 2:15–2:25 · Thảo luận diffusion planner

- Đọc [READING.md](../../docs/READING.md) mục 1. Ghi một câu trả lời ngắn cho câu hỏi thảo luận 1 vào nháp báo cáo.

## 2:25–3:00 · Báo cáo và kiểm tra

- Chép [mẫu AV](../../report/individual/AV-template.md) thành `report/individual/<MSSV>_<HoTen>.md` ở gốc repo. Điền hết các chỗ `<điền ...>` bằng số đo.
- Mọi câu so sánh có metric và tốc độ / mức trễ.
- `python verify.py --rerun`: mọi mục PASS. Nếu đã chạy `tier`, thêm `--eval-code MA_LOP` với mã Key Coach đã phát.
- Kiểm tra danh sách file theo [SUBMISSION.md](SUBMISSION.md).
