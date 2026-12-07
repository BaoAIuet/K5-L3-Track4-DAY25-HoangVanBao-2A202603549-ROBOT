# Nộp bài Day 25 · K5 L3L4 · Track 4 · Nhánh AV

Nộp URL fork GitHub **Public** cá nhân trên LMS. Giữ nguyên cấu trúc lab để Coach chạy lại test và thí nghiệm.

## Tên repo

`K5-<Level>-Track4-DAY25-HoVaTen-MSSV-AV`. Dùng `L3` hoặc `L4` theo lớp. Họ tên viết không dấu, không khoảng trắng. Thay `MSSV` bằng mã số học viên.

## File nộp

| File | Nội dung |
|---|---|
| `av/av_lab/solution.py` | Code TODO 1–7 (và bonus nếu làm). Giữ các file khác của lab. |
| `av/results.json` | Do `run_lab.py` sinh ra: dự đoán, `parking`, `delay_sweep`, `tune`, `eval` (và `tier` nếu làm bonus). |
| `av/results/*.csv` | `parking.csv`, `delay_sweep.csv`, `tune.csv`, `eval.csv`, `runs.csv` (và `tier.csv` nếu có). |
| `av/report.md` | Báo cáo theo `report_template.md`. |
| Biểu đồ (bonus trình bày) | Ảnh PNG trong `av/figures/` và script vẽ `av/figures/plot.py`. Mỗi ảnh dưới 500 KB. |

**Không commit:** `.venv/`, `__pycache__/`, file tạm, token hay mật khẩu.

## Kiểm tra trước khi nộp

Nếu đã sửa `solution.py` sau khi chạy thí nghiệm, [tạo lại kết quả AV](README.md#chạy-lại-thí-nghiệm) và cập nhật báo cáo trước khi kiểm.

Điền `report.md`, rồi chạy từ bên trong `av/` bằng môi trường Python của nhánh:

```bash
python -m pytest -q
```

Chọn một lệnh kiểm phù hợp với bài nộp.

- Bài không có bonus `tier`: `python verify.py --rerun`.
- Bài có bonus `tier`: `python verify.py --rerun --eval-code MA_LOP`. Thay `MA_LOP` bằng mã Key Coach đã phát.

`verify.py` in `[PASS]` hoặc `[FAIL]` cho mỗi mục. Sửa hết các mục FAIL trước khi nộp. `--rerun` chạy lại các thí nghiệm để so với `results.json`. Nếu đã chạy quét trễ với `--mpc`, bước kiểm có thể mất vài phút.

## Đẩy repo và gửi link

1. Dùng fork Public đã tạo ở [Bước 0](../README.md#bắt-đầu). Nếu đang ở `av/`, chạy `cd ..` để về gốc fork.
2. Từ gốc fork, thêm code, kết quả và báo cáo.

   ```sh
   git add -- av/av_lab/solution.py av/results.json av/results/ av/report.md
   ```

   Nếu làm bonus biểu đồ, thêm cả ảnh và script trước khi commit.

   ```sh
   git add -f -- av/figures/*.png
   git add -- av/figures/plot.py
   ```

3. Kiểm tra danh sách tệp, rồi commit và push.

   ```sh
   git diff --cached --name-only
   git commit -m "Nộp bài Day 25 AV"
   git push
   ```

4. Mở trang chính của fork trong cửa sổ ẩn danh để kiểm tra người chấm xem được, rồi nộp URL trang đó trên LMS.

Hạn mặc định: **23:59 ngày 11/12/2026, giờ Việt Nam (UTC+7)**, trừ khi Key Coach thông báo mốc khác.
