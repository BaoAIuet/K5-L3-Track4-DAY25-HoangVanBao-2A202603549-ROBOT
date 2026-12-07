# Rubric Day 25 · Lập kế hoạch và điều khiển · Nhánh AV

Cách chia 35 / 20 / 20 / 15 / 10 và các mức thử thách bonus lấy từ lab Ngày 10 của anh Nguyễn Mậu Dũng. Các mục bên trong mỗi phần được viết lại cho TODO và thí nghiệm của lab này.

| Phần | Điểm | Tiêu chí | Bằng chứng |
|---|---|---|---|
| **Hiệu quả** | 35 | | |
| | 14 | TODO 1–7 qua test, 2 điểm mỗi TODO (TODO có nhiều test thì chia đều) | `python -m pytest -q tests/test_todos.py` |
| | 6 | Đỗ xe: 2 điểm cho mỗi bãi (trong 3 bãi) có đường hợp lệ, tới đích, không va chạm | `parking.n_ok`, `results/parking.csv` |
| | 5 | Controller hoàn thành 4/4 seed eval ở trễ 0 | `eval.quality.n_completed` |
| | 10 | Chất lượng ở trễ 0, trung vị trên 4 seed eval: CTE rms ≤ 0,30 m (3 điểm), `jerk_max_settled` ≤ 8 m/s³ (4 điểm), gia tốc ngang lớn nhất ≤ 3,0 m/s² (3 điểm) | `eval.quality.meets` |
| **Dự đoán** | 20 | | |
| | 12 | Ba dự đoán A, B, C (4 điểm mỗi dự đoán) ghi **trước** khi chạy thí nghiệm, có cơ chế. Báo cáo đối chiếu từng dự đoán với kết quả và giải thích chỗ sai. Đoán sai mà giải thích đúng vẫn đủ điểm | `predictions` trong `results.json` (thời điểm ghi), mục "Dự đoán" của báo cáo |
| | 8 | Ghi dự đoán trước thí nghiệm. Chọn tham số từ seed tuning trước mỗi lượt `eval`. Nếu đã có `eval` mà cần chạy lại vì lý do kỹ thuật, làm theo [hướng dẫn chạy lại](README.md#chạy-lại-thí-nghiệm) và ghi lý do trong báo cáo. Bài vẫn có thể đạt đủ 8 điểm nếu đáp ứng các yêu cầu này | `results/runs.csv` và mục Controller cao tốc của báo cáo, do Coach đối chiếu |
| **Chẩn đoán** | 20 | | |
| | 8 | Cơ chế trễ actuator: dùng quãng `v·τ` và hình học của từng luật lái để giải thích luật nào hỏng trước (nếu có) và vì sao. Có ít nhất một phép tính bằng số | mục 2 của báo cáo |
| | 7 | Mọi câu so sánh hay xếp hạng nêu **metric** và **điều kiện** (tốc độ, mức trễ). Mỗi câu thiếu một trong hai bị trừ 1 điểm, tối đa trừ 7 | toàn bộ báo cáo |
| | 5 | Ba giới hạn cụ thể của kết luận, có câu trả lời thảo luận diffusion planner | mục 4 của báo cáo |
| **Bảo vệ miệng** | 15 | Coach hỏi 2–3 câu trong buổi hoặc sau buổi. Ví dụ: "Nếu tăng `l_d` của pure pursuit gấp đôi thì ở trễ 0,3 s chuyện gì xảy ra?", "Vì sao `jerk_max` cả lượt không dùng để so độ êm được?", "Chỉ vào dòng code chống bão hoà tích phân của bạn" | Trao đổi trực tiếp |
| **Tái lập** | 10 | | |
| | 6 | Chạy bộ kiểm theo [hướng dẫn nộp](SUBMISSION.md#kiểm-tra-trước-khi-nộp) và sửa hết mục FAIL. Bài đã chạy `tier` cần thêm `--eval-code MA_LOP` với mã Key Coach đã phát. | đầu ra `verify.py` |
| | 4 | Repo đủ file theo [SUBMISSION.md](SUBMISSION.md), không có file thừa (`.venv/`, ảnh chụp màn hình lớn, dữ liệu ngoài) | danh sách file trên GitHub |
| **Tổng phần bắt buộc** | **100** | | |

## Bonus (tổng bonus tối đa +10, tổng điểm tối đa 100)

| Bonus | Điểm | Điều kiện |
|---|---|---|
| Mức thử thách (một mức, mức cao nhất đạt được) | +3 Challenge · +6 Boss · +8 Boss++ · +10 Thách thức mở | `tier` trong `results.json`, chạy `verify.py --rerun --eval-code MA_LOP` với mã chính thức. Bảng ngưỡng trong [README](README.md#bonus-tối-đa-10-tổng-tối-đa-100) |
| MPC | +3 | Test `mpc` PASS, `sweep-delay --mpc` có trong `results.json`, báo cáo so MPC (có và không bù trễ) với pure pursuit và Stanley ở cùng tốc độ và mức trễ |
| Safety filter | +3 | Test `safety` PASS, `eval --safety` có trong `results.json`, báo cáo nêu filter đổi an toàn lấy gì bằng `jerk_max_settled` và CTE rms |
| Trình bày | +2 | Ít nhất một biểu đồ vẽ từ `results/*.csv`, có nhãn trục, đơn vị, chú thích |

Điểm cuối bằng điểm bắt buộc cộng bonus, tối đa 100 điểm. Áp dụng trần 60 nếu có vi phạm ở mục dưới.

## Trần điểm

Bài bị giới hạn ở **60 điểm** nếu một trong các điều sau xảy ra:

1. Số đo thực nghiệm trong báo cáo không khớp với `results.json` hoặc với lần chạy lại của `verify.py --rerun`.
2. Học viên dùng kết quả trên seed eval để chọn tham số, chẳng hạn sửa `tune` để quét trên seed eval hoặc chọn tham số theo kết quả giữa các lượt `eval`.
3. Sửa tay `results.json` hay `results/*.csv`, sửa hoặc xoá test, sửa `verify.py`, `run_lab.py`, `av_lab/experiments.py`, `av_lab/delay.py`, `av_lab/scaffold.py` hay `avsim/`.

Ngưỡng của mọi mức thử thách công khai trong README và trong `run_lab.py`. Đây là chủ ý: bạn biết trước đích, việc của bạn là đạt nó bằng controller tự viết.
