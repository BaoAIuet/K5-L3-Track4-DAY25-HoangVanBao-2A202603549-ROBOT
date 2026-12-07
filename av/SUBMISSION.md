# Nộp bài Day 25 · K5 L3L4 · Track 4 · Nhánh AV

Nộp một repo GitHub cá nhân. Giữ nguyên cấu trúc lab để Coach chạy lại test và thí nghiệm.

## Tên repo

`K5-L3L4-Track4-DAY25-HoVaTen-MSSV-AV`. Họ tên viết không dấu, không khoảng trắng. Thay `MSSV` bằng mã số học viên.

## File nộp

| File | Nội dung |
|---|---|
| `av/av_lab/solution.py` | Code TODO 1–7 (và bonus nếu làm). Giữ các file khác của lab. |
| `av/results.json` | Do `run_lab.py` sinh ra: dự đoán, `parking`, `delay_sweep`, `tune`, `eval` (và `tier` nếu làm bonus). |
| `av/results/*.csv` | `parking.csv`, `delay_sweep.csv`, `tune.csv`, `eval.csv`, `runs.csv` (và `tier.csv` nếu có). |
| `av/report.md` | Báo cáo theo `report_template.md`. |
| Biểu đồ (bonus trình bày) | Ảnh trong `av/figures/` và script vẽ. `.gitignore` chặn `*.png`, nên thêm bằng `git add -f av/figures/*.png`. Mỗi ảnh dưới 500 KB. |

**Không commit:** `.venv/`, `__pycache__/`, file tạm, token hay mật khẩu.

## Kiểm tra trước khi nộp

Từ bên trong `av/`:

```bash
python -m pytest -q
python verify.py --rerun
```

`verify.py` in một dòng `[PASS]` hoặc `[FAIL]` cho mỗi mục, dòng cuối là `N/M mục PASS`. Sửa hết các mục FAIL trước khi nộp. `--rerun` chạy lại đỗ xe, quét trễ, tune và eval (khoảng 1 phút) rồi so với `results.json`.

## Đẩy repo và gửi link

1. Tạo repo GitHub trống với tên như trên. Nếu `origin` đang trỏ về repo đề:

   ```bash
   git remote rename origin upstream
   git remote add origin https://github.com/TaiKhoan/TenRepo.git
   ```

2. Thêm code, kết quả và báo cáo, kiểm tra danh sách file rồi commit:

   ```bash
   git add -- av/av_lab/solution.py av/results.json av/results/ av/report.md
   git diff --cached --name-only
   git commit -m "Nộp bài Day 25 AV"
   git push -u origin HEAD
   ```

3. Mở repo trên GitHub để kiểm tra, rồi gửi URL vào kênh nhận bài Day 25. Nếu repo riêng tư, cấp quyền xem theo hướng dẫn của lớp.

Hạn mặc định: **23:59 ngày 11/12/2026, giờ Việt Nam (UTC+7)**, trừ khi Key Coach thông báo mốc khác.
