# Nộp bài Day 25 · K5 L3L4 · Track 4 · Nhánh Robot

Xem [quy ước tên fork và hạn nộp](../../SUBMISSION.md). Nộp URL fork GitHub **Public** cá nhân trên LMS.

## Tệp nộp

| Tệp | Nội dung |
|---|---|
| `src/robot/robot_lab/solution.py` | Code TODO 1–7 và phần bonus nếu làm. |
| `src/robot/results.json` | Do `run_all.py` sinh ra, gồm dự đoán, `arm`, `matrix`, `phase` và `noise` nếu làm bonus. |
| `src/robot/results/*.csv` | `matrix.csv`, `phase.csv`, `runs.csv` và `noise.csv` nếu có. |
| `report/individual/<MSSV>_<HoTen>.md` | Một báo cáo theo [mẫu Robot](../../report/individual/ROBOT-template.md). [Cách đặt tên](../../report/individual/README.md). |
| Biểu đồ nếu làm bonus | Ảnh PNG trong `src/robot/figures/` và script `src/robot/figures/plot.py`. Mỗi ảnh dưới 500 KB. |

**Không commit** `.venv/`, `__pycache__/`, tệp tạm, token hay mật khẩu.

## Chạy lại sau khi sửa code

Nếu đã sửa `solution.py` sau khi có kết quả hoặc bộ kiểm báo lệch `solution_sha`, hãy tạo lại kết quả trước khi nộp. Khi đã ghi đủ hai dự đoán A và B, chạy từ `src/robot/` và thay `2xxxxxxx` bằng MSSV của bạn.

```sh
python run_all.py all --mssv 2xxxxxxx
```

- Nếu đã chạy bonus đường A*, thêm `--astar`. Nếu đã chạy bonus quét nhiễu LiDAR, thêm `--noise`. Nếu đã làm cả hai, thêm cả hai cờ vào lệnh trên.
- Giữ nguyên dự đoán đã khóa và `results/runs.csv`. Ghi lý do chạy lại, cập nhật số đo trong báo cáo rồi kiểm tra trước khi nộp.

## Kiểm tra trước khi nộp

Điền báo cáo cá nhân. Nếu TN A có ít hơn hai chỉ số eval, ghi số đo hiện có, số lượt tới đích dạng `X/5` và lý do thiếu số đo theo [mẫu báo cáo Robot](../../report/individual/ROBOT-template.md#2-planner--controller-tn-a). Từ `src/robot/`, dùng môi trường Python của nhánh để chạy kiểm thử.

```sh
python -m pytest -q
python verify.py --rerun
```

Bộ kiểm in `[PASS]` hoặc `[FAIL]` cho mỗi mục. Sửa hết các mục FAIL trước khi nộp. Bộ kiểm so kết quả chạy lại và bỏ qua thời gian lập kế hoạch đo bằng đồng hồ.

## Đẩy repo và gửi link

1. Về gốc fork. Nếu đang ở `src/robot/`, chạy `cd ../..`.
2. Thay `2A20260001_NguyenVanAn.md` bằng tên báo cáo của bạn rồi thêm mã, kết quả và báo cáo.

   ```sh
   git add -- src/robot/robot_lab/solution.py src/robot/results.json src/robot/results/ report/individual/2A20260001_NguyenVanAn.md
   ```

   Nếu làm bonus biểu đồ, thêm ảnh và script.

   ```sh
   git add -f -- src/robot/figures/*.png
   git add -- src/robot/figures/plot.py
   ```

3. Kiểm tra tệp, commit và push.

   ```sh
   git diff --cached --name-only
   git commit -m "Nộp bài Day 25 ROBOT"
   git push
   ```

4. [Kiểm quyền xem và nộp link trên LMS](../../SUBMISSION.md#gửi-link).
