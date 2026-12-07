# Quy tắc Day 25 · K5 L3L4 · Track 4 · Nhánh Robot

Quy tắc chung cho cả hai nhánh nằm ở [../RULES.md](../../RULES.md). Dưới đây là phần riêng của nhánh Robot.

## Bài cá nhân và kết quả thực nghiệm

- Chỉ sửa `robot_lab/solution.py` (và thêm script vẽ biểu đồ nếu làm bonus trình bày).
- Không sửa `run_all.py`, `verify.py`, `robot_lab/world.py`, `robot_lab/experiments.py` hay `tests/`. Không đổi lưới quét (`PLANNERS`, `LOOKAHEADS`, `PHASE_LOOKAHEADS`, `WIDTHS`, `NOISE`), biên làm phồng, `v_ref`, số seed hay quy tắc `choose`.
- Muốn thử thêm (ví dụ `v_ref` 0,8 m/s, góc hành lang gắt hơn) thì gọi `robot_lab.experiments.run_matrix` / `phase_map` hoặc `solution.navigate` trong một script riêng, ghi lệnh và số vào báo cáo, ghi rõ đây là thí nghiệm thêm.
- Dự đoán ghi bằng `run_all.py predict` trước khi chạy thí nghiệm. Không xoá hay viết lại `results.json` để đổi dự đoán.
- Cấu hình được chọn trên seed tuning, báo số trên seed eval. Chạy lại `matrix` hay `phase` sau khi đã xem kết quả eval thì phải ghi lý do trong báo cáo. `results/runs.csv` lưu thứ tự các lệnh.
- `verify.py` kiểm `results.json`, `results/*.csv` và `results/runs.csv` với nhau và với `solution.py` hiện tại (qua mã hash). Nếu sửa `solution.py` sau khi có kết quả, [tạo lại kết quả bằng lệnh trong hướng dẫn nộp](SUBMISSION.md#chạy-lại-sau-khi-sửa-code). Không sửa tay, xoá hay chép đè các file kết quả. Khi chấm, coach chạy lại bài của bạn trong một starter sạch.
- RRT* chỉ được dùng `rng` truyền vào, không dùng `np.random` toàn cục hay `random`, để `verify.py --rerun` ra cùng kết quả.

## Mô phỏng

`robot_lab/world.py` là mô phỏng numpy 2D viết riêng cho lab: robot tròn, unicycle 20 Hz, LiDAR 2D không phản xạ nhiều lần, va chạm kiểm bằng hàm khoảng cách. Không có trượt bánh, không có động lực học. Khi viết báo cáo, mô tả đúng như vậy và không suy kết quả ra robot thật.

## Dùng AI và trao đổi bài

Làm theo thông báo của Key Coach về phạm vi dùng AI và mức trao đổi bài được phép. Ghi phần hỗ trợ đã dùng vào mục "Ghi nhận hỗ trợ" của báo cáo. Bạn phải giải thích được mọi dòng trong `solution.py` khi bảo vệ miệng.

## Nộp bài

Theo [SUBMISSION.md](SUBMISSION.md). Hạn mặc định **23:59 ngày 11/12/2026 (UTC+7)**, trừ khi Key Coach thông báo mốc khác. Không commit token, mật khẩu hay khoá API.
