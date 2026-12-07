# Quy tắc Day 25 · K5 L3L4 · Track 4 · Nhánh AV

Quy tắc chung cho cả hai nhánh nằm ở [../RULES.md](../../RULES.md). Dưới đây là phần riêng của nhánh AV.

## Bài cá nhân và kết quả thực nghiệm

- Chỉ sửa `av_lab/solution.py` (và thêm script vẽ biểu đồ nếu làm bonus trình bày).
- Không sửa `run_lab.py`, `verify.py`, `av_lab/experiments.py`, `av_lab/delay.py`, `av_lab/scaffold.py`, `tests/` hay `avsim/`. Không đổi lưới quét (`DELAYS`, `SPEEDS`, `K_LATS`, `K_SOFTS`), số seed hay ngưỡng chất lượng.
- Tự viết code trong các khối TODO. Được đọc code có sẵn trong `avsim/` (ví dụ `avsim/realdata/planning.py`) để tham khảo, nhưng không gọi thẳng các hàm lập kế hoạch hay bám đường trong đó thay cho phần TODO.
- Muốn thử thêm (ví dụ `l_d` khác, mức trễ 0,15 s) thì gọi `av_lab.experiments.episode` trong một script riêng, ghi lệnh và số vào báo cáo, ghi rõ đây là thí nghiệm thêm.
- Dự đoán ghi bằng `run_lab.py predict` trước khi chạy thí nghiệm. Không xoá hay viết lại `results.json` để đổi dự đoán.
- Chọn tham số trên seed tuning (`tune`), báo số trên seed eval (`eval`). Nếu cần chạy lại vì lý do kỹ thuật, làm theo [hướng dẫn chạy lại](README.md#chạy-lại-thí-nghiệm), giữ `results/runs.csv` và ghi lý do trong mục Controller cao tốc của báo cáo. Coach đối chiếu nhật ký và lý do khi chấm 8 điểm quy trình.
- `verify.py` kiểm `results.json`, `results/*.csv` và `results/runs.csv` với nhau và với `solution.py` hiện tại (qua mã hash). Sửa `solution.py` sau khi chạy thì phải chạy lại các lệnh đã chạy. Không sửa tay, xoá hay chép đè các file kết quả. Khi chấm, coach chạy lại bài của bạn trong một starter sạch.

## AI-SIM và ghi công

- `avsim/` là AI20K-AV-SIM của anh Nguyễn Mậu Dũng, MIT licence. Giữ `LICENSE` và `NOTICE` trong repo nộp.
- Trễ actuator là phần bọc ngoài của lab (`av_lab/delay.py`), không phải tính năng của AV-SIM gốc. Khi viết báo cáo, mô tả đúng như vậy.

## Dùng AI và trao đổi bài

Làm theo thông báo của Key Coach về phạm vi dùng AI và mức trao đổi bài được phép. Ghi phần hỗ trợ đã dùng vào mục "Ghi nhận hỗ trợ" của báo cáo. Bạn phải giải thích được mọi dòng trong `solution.py` khi bảo vệ miệng.

## Nộp bài

Theo [SUBMISSION.md](SUBMISSION.md). Hạn mặc định **23:59 ngày 11/12/2026 (UTC+7)**, trừ khi Key Coach thông báo mốc khác. Không commit token, mật khẩu hay khoá API.
