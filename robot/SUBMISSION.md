# Nộp bài Day 25 · K5 L3L4 · Track 4 · Nhánh Robot

Nộp URL fork GitHub **Public** cá nhân trên LMS. Giữ nguyên cấu trúc lab để Coach chạy lại test và thí nghiệm.

## Tên repo

`K5-<Level>-Track4-DAY25-HoVaTen-MSSV-ROBOT`. Dùng `L3` hoặc `L4` theo lớp. Họ tên viết không dấu, không khoảng trắng. Thay `MSSV` bằng mã số học viên.

## File nộp

| File | Nội dung |
|---|---|
| `robot/robot_lab/solution.py` | Code TODO 1–7 (và bonus nếu làm). Giữ các file khác của lab. |
| `robot/results.json` | Do `run_all.py` sinh ra: dự đoán, `arm`, `matrix`, `phase` (và `noise` nếu làm bonus). |
| `robot/results/*.csv` | `matrix.csv`, `phase.csv`, `runs.csv` (và `noise.csv` nếu có). |
| `robot/report.md` | Báo cáo theo `report_template.md`. |
| Biểu đồ (bonus trình bày) | Ảnh PNG trong `robot/figures/` và script vẽ `robot/figures/plot.py`. Mỗi ảnh dưới 500 KB. |

**Không commit:** `.venv/`, `__pycache__/`, file tạm, token hay mật khẩu.

## Kiểm tra trước khi nộp

Điền `report.md`, rồi chạy từ bên trong `robot/` bằng môi trường Python của nhánh:

```bash
python -m pytest -q
python verify.py --rerun
```

`verify.py` in một dòng `[PASS]` hoặc `[FAIL]` cho mỗi mục, dòng cuối là `N/M mục PASS`. Sửa hết các mục FAIL trước khi nộp. `--rerun` chạy lại `arm`, `matrix`, `phase` (và `noise` nếu có), mất dưới 1 phút, rồi so với `results.json`. Thời gian chạy đo bằng đồng hồ (`plan_time_ms`) không được so.

## Đẩy repo và gửi link

1. Dùng fork Public đã tạo ở [Bước 0](../README.md#bắt-đầu). Nếu đang ở `robot/`, chạy `cd ..` để về gốc fork.
2. Từ gốc fork, thêm code, kết quả và báo cáo.

   ```sh
   git add -- robot/robot_lab/solution.py robot/results.json robot/results/ robot/report.md
   ```

   Nếu làm bonus biểu đồ, thêm cả ảnh và script trước khi commit.

   ```sh
   git add -f -- robot/figures/*.png
   git add -- robot/figures/plot.py
   ```

3. Kiểm tra danh sách tệp, rồi commit và push.

   ```sh
   git diff --cached --name-only
   git commit -m "Nộp bài Day 25 ROBOT"
   git push
   ```

4. Mở trang chính của fork trong cửa sổ ẩn danh để kiểm tra người chấm xem được, rồi nộp URL trang đó trên LMS.

Hạn mặc định: **23:59 ngày 11/12/2026, giờ Việt Nam (UTC+7)**, trừ khi Key Coach thông báo mốc khác.
