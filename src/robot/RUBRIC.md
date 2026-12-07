# Rubric Day 25 · Lập kế hoạch và điều khiển · Nhánh Robot

Thang 100 điểm, bonus tối đa +10, tổng điểm tối đa 100.

| Phần | Điểm | Tiêu chí | Bằng chứng |
|---|---|---|---|
| **TODO qua test** | 30 | | `python -m pytest -q tests/test_todos.py` |
| | 4 | TODO 1 · FK, IK cả hai nhánh khuỷu, ngoài tầm với | `pytest -k todo1` |
| | 4 | TODO 2 · làm phồng, lưới từ LiDAR | `pytest -k todo2` |
| | 5 | TODO 3 · A* tối ưu, không cắt góc | `pytest -k todo3` |
| | 5 | TODO 4 · RRT* (chọn cha, nối lại, chạy tiếp sau khi chạm đích) | `pytest -k todo4` |
| | 4 | TODO 5 · cắt tắt, độ cong có dấu | `pytest -k todo5` |
| | 4 | TODO 6 · pure pursuit cho unicycle | `pytest -k todo6` |
| | 4 | TODO 7 · vòng kín | `pytest -k todo7` |
| | | TODO có nhiều test thì chia đều điểm cho các test | |
| **Thí nghiệm và chọn cấu hình** | 15 | | |
| | 3 | `arm` chạy, `arm.ok` đúng | `results.json` |
| | 6 | TN A đủ 60 lượt tuning, cặp chọn khớp `experiments.choose`, eval chỉ dùng cặp đó trên 5 seed eval | `matrix` trong `results.json`, `results/matrix.csv` |
| | 6 | TN B đủ 210 lượt tuning, `l_d` chọn cho từng bề rộng khớp `choose`, eval chỉ dùng `l_d` đã chọn | `phase` trong `results.json`, `results/phase.csv` |
| **Tái lập và quy trình** | 15 | | |
| | 8 | `python verify.py --rerun` không có mục FAIL | đầu ra `verify.py` |
| | 4 | `results/runs.csv` cho thấy quy trình: dự đoán → chạy, không chạy lại thí nghiệm sau khi đã xem kết quả eval mà không ghi lý do | `results/runs.csv` |
| | 3 | Repo đủ file theo [SUBMISSION.md](SUBMISSION.md), không có file thừa (`.venv/`, ảnh lớn, dữ liệu ngoài) | danh sách file trên GitHub |
| **Báo cáo** | 40 | | `report/individual/<MSSV>_<HoTen>.md` |
| | 4 | Tay máy và lưới: số điểm với tới được, sai số FK, số ô của một vật cản điểm sau khi làm phồng, có phép tính | mục 1 |
| | 8 | Dự đoán A và B (4 điểm mỗi dự đoán) ghi **trước** khi chạy, có cơ chế. Báo cáo đối chiếu với kết quả và giải thích chỗ sai. Đoán sai mà giải thích đúng vẫn đủ điểm | `predictions` trong `results.json`, mục 0 |
| | 8 | TN A: bảng planner × `l_d`, cặp chọn và số eval, so thời gian lập kế hoạch, cơ chế của các lượt va chạm (dựa trên ít nhất một số đo, ví dụ khoảng hở hay độ cong). Nếu thiếu số đo eval, ghi số lượt tới đích, số đo hiện có và lý do theo mẫu báo cáo | mục 2 |
| | 10 | TN B (câu hỏi mở): mô tả ranh giới bằng quan hệ gần đúng giữa `l_d` và `W` (3), giải thích bằng hình học có ít nhất một phép tính (4), nêu một trường hợp quan hệ đó có thể sai và cách kiểm (3). Chấm theo lập luận và bằng chứng, không theo một đáp án định sẵn | mục 3 |
| | 6 | Mọi câu so sánh hay xếp hạng nêu **metric** và **điều kiện** (`v_ref`, `l_d`, bề rộng). Mỗi câu thiếu một trong hai bị trừ 1 điểm, tối đa trừ 6 | toàn bộ báo cáo |
| | 4 | Ba giới hạn cụ thể của kết luận, có câu trả lời thảo luận diffusion planner | mục 4 |
| **Tổng phần bắt buộc** | **100** | | |

Coach có thể hỏi 2–3 câu trong buổi hoặc sau buổi, ví dụ: "Chỉ vào dòng chọn cha trong RRT* của bạn", "Vì sao `idx` của pure pursuit không được lùi?", "Nếu bỏ làm phồng thì TN A thay đổi thế nào?". Không giải thích được code của chính mình thì điểm TODO tương ứng bị xét lại.

## Bonus (tổng bonus tối đa +10, tổng điểm tối đa 100)

| Bonus | Điểm | Điều kiện |
|---|---|---|
| Lập lại kế hoạch trên bản đồ tự dựng | +5 | Test `bonus` PASS, `noise` có trong `results.json`, báo cáo so tỉ lệ tới đích ở 4 mức nhiễu với TN A và phân tích ít nhất một lượt hỏng (dùng `status`, `min_clearance`, `n_replans`) |
| Ranh giới với đường A* | +3 | `phase --astar` có trong `results.json`, báo cáo so ranh giới khi bám tâm hành lang và khi bám đường A* ở cùng `v_ref` |
| Trình bày | +2 | Ít nhất một biểu đồ vẽ từ `results/*.csv`, có nhãn trục, đơn vị, chú thích |

Điểm cuối bằng điểm bắt buộc cộng bonus, tối đa 100 điểm. Áp dụng trần 60 nếu có vi phạm ở mục dưới.

## Trần điểm

Bài bị giới hạn ở **60 điểm** nếu một trong các điều sau xảy ra:

1. Số đo thực nghiệm trong báo cáo không khớp với `results.json` hoặc với lần chạy lại của `verify.py --rerun`.
2. Cấu hình được chọn bằng seed eval (ví dụ sửa `run_all.py` để chọn trên seed eval, hoặc chạy lại thí nghiệm nhiều lần cho tới khi eval đẹp mà báo cáo không nói rõ).
3. Sửa tay `results.json` hay `results/*.csv`, sửa hoặc xoá test, sửa `verify.py`, `run_all.py`, `robot_lab/world.py` hay `robot_lab/experiments.py`.
