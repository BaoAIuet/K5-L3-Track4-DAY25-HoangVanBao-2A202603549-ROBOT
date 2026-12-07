# Nộp bài Day 25 · K5 L3L4 · Track 4 · Nhánh AV

Xem [quy ước tên fork và hạn nộp](../../SUBMISSION.md). Nộp URL fork GitHub **Public** cá nhân trên LMS.

## Tệp nộp

| Tệp | Nội dung |
|---|---|
| `src/av/av_lab/solution.py` | Code TODO 1–7 và phần bonus nếu làm. |
| `src/av/results.json` | Do `run_lab.py` sinh ra, gồm dự đoán, `parking`, `delay_sweep`, `tune`, `eval` và `tier` nếu làm bonus. |
| `src/av/results/*.csv` | `parking.csv`, `delay_sweep.csv`, `tune.csv`, `eval.csv`, `runs.csv` và `tier.csv` nếu có. |
| `report/individual/<MSSV>_<HoTen>.md` | Một báo cáo theo [mẫu AV](../../report/individual/AV-template.md). [Cách đặt tên](../../report/individual/README.md). |
| Biểu đồ nếu làm bonus | Ảnh PNG trong `src/av/figures/` và script `src/av/figures/plot.py`. Mỗi ảnh dưới 500 KB. |

**Không commit** `.venv/`, `__pycache__/`, tệp tạm, token hay mật khẩu.

## Kiểm tra trước khi nộp

Nếu đã sửa `solution.py` sau khi chạy thí nghiệm, [tạo lại kết quả AV](README.md#chạy-lại-thí-nghiệm) và cập nhật báo cáo trước khi kiểm.

Điền báo cáo cá nhân. Từ `src/av/`, dùng môi trường Python của nhánh để chạy kiểm thử.

```sh
python -m pytest -q
```

Chọn lệnh kiểm theo bài nộp.

- Bài không có bonus `tier` dùng `python verify.py --rerun`.
- Bài có bonus `tier` dùng `python verify.py --rerun --eval-code MA_LOP`. Thay `MA_LOP` bằng mã Key Coach đã phát.

Bộ kiểm in `[PASS]` hoặc `[FAIL]` cho mỗi mục. Sửa hết các mục FAIL trước khi nộp. Nếu đã chạy quét trễ với `--mpc`, bước kiểm có thể mất vài phút.

## Đẩy repo và gửi link

1. Về gốc fork. Nếu đang ở `src/av/`, chạy `cd ../..`.
2. Thay `2A20260001_NguyenVanAn.md` bằng tên báo cáo của bạn rồi thêm mã, kết quả và báo cáo.

   ```sh
   git add -- src/av/av_lab/solution.py src/av/results.json src/av/results/ report/individual/2A20260001_NguyenVanAn.md
   ```

   Nếu làm bonus biểu đồ, thêm ảnh và script.

   ```sh
   git add -f -- src/av/figures/*.png
   git add -- src/av/figures/plot.py
   ```

3. Kiểm tra tệp, commit và push.

   ```sh
   git diff --cached --name-only
   git commit -m "Nộp bài Day 25 AV"
   git push
   ```

4. [Kiểm quyền xem và nộp link trên LMS](../../SUBMISSION.md#gửi-link).
