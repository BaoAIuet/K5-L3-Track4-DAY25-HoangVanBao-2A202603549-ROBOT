<p align="center">
  <img src="../../docs/guide/assets/hero.svg" alt="Lập kế hoạch và điều khiển · Track 4 · Day 25" width="100%">
</p>

<p align="center">
  <img alt="Nhánh" src="https://img.shields.io/badge/nh%C3%A1nh-Robot-2f8f5b?style=flat-square">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-1a3355?style=flat-square">
  <img alt="TODO" src="https://img.shields.io/badge/TODO-7-c83538?style=flat-square">
  <img alt="Phần cứng" src="https://img.shields.io/badge/CPU-offline-2f8f5b?style=flat-square">
  <img alt="Sim" src="https://img.shields.io/badge/sim-numpy%202D-667085?style=flat-square">
</p>

<h3 align="center">Planner tìm ra đường ngắn nhất,<br><em>nhưng robot có đi theo nó được không, và đi nhanh tới đâu?</em></h3>

# Day 25 · Lập kế hoạch và điều khiển · Nhánh Robot

**K5 L3L4 · Track 4 · Day 25 (11/12/2026) · CS10 Kinematics, Motion Planning & Control · Bài nộp cá nhân.** Xem thêm: [checkpoint](CHECKPOINTS.md), [quy tắc](RULES.md), [hướng dẫn nộp](SUBMISSION.md), [rubric](RUBRIC.md).

Bạn tự viết các khối của một chồng điều hướng robot trong nhà:

- động học thuận và ngược của tay máy 2 khâu phẳng;
- lưới chiếm chỗ từ một lượt quét LiDAR 2D, có làm phồng vật cản;
- A* trên lưới 8 hướng;
- RRT* trong mặt phẳng;
- làm mượt đường bằng cắt tắt ngẫu nhiên, và đo độ cong còn lại;
- pure pursuit cho robot vi sai (mô hình unicycle);
- vòng kín: bám đường tới đích, va chạm hoặc hết giờ.

Mọi thứ chạy trong một mô phỏng numpy 2D viết riêng cho lab (`robot_lab/world.py`): robot tròn bán kính 0,2 m, 20 Hz, `v ≤ 0,8 m/s`, `ω ≤ 2 rad/s`, có giới hạn gia tốc. Sau đó bạn đo hai điều:

| Thí nghiệm | Câu hỏi | Lệnh |
|---|---|---|
| **A** · Planner × controller | 4 planner (A*, A* + làm mượt, RRT*, RRT* + làm mượt) × 3 khoảng nhìn trước (0,3 / 0,6 / 1,0 m) trong phòng 10 × 10 m có 10 vật cản, `v_ref` 0,6 m/s: cặp nào tới đích, nhanh nhất, ít sát vật cản nhất? | `matrix` |
| **B** · Khoảng nhìn trước × bề rộng hành lang (**câu hỏi mở**) | Hành lang zig-zag rộng 0,6 → 1,6 m, khoảng nhìn trước 0,2 → 1,4 m: ranh giới giữa "tới đích" và "va chạm" nằm ở đâu, và nó phụ thuộc bề rộng thế nào? | `phase` |

```
bản đồ (hoặc LiDAR) → lưới chiếm chỗ + làm phồng → A* / RRT* → làm mượt → pure pursuit → unicycle 20 Hz
```

| A* + pure pursuit trên robot 3D | IK trên tay máy 3D |
|---|---|
| <img src="../../docs/guide/assets/robot-nav-3d.gif" alt="TurtleBot3 trong MuJoCo 3D quét LiDAR, đi theo đường A* (chấm cam) bằng pure pursuit, vết thật màu xanh" width="420"> | <img src="../../docs/guide/assets/robot-arm-ik.gif" alt="Tay Franka Panda trong MuJoCo 3D bám waypoint bằng động học ngược, gắp khối đỏ đặt vào ô xanh" width="420"> |
| Chấm cam: đường A* trên lưới làm phồng. Chấm xanh: vết robot do pure pursuit lái. Tia đỏ: LiDAR 90 tia. Tua nhanh 4× | Chấm cam: quỹ đạo đầu kẹp đặt trước. Chấm xanh: vết đầu kẹp sau khi IK giải góc khớp mỗi bước |

Hai clip quay từ bản 3D MuJoCo trong repo mô phỏng robot `track4-sim-resources` của Track 4, do **Trần Đình Minh Vương (CAIR, lead mảng làm dữ liệu cho Imitation learning from Demonstrations)** phát triển. Clip giúp bạn thấy các khối mình viết chạy trên robot có bánh xe và khớp thật. Bài lab dùng bản numpy 2D ở trên (robot vi sai tròn, tay 2 khâu phẳng) nên chạy nhanh và chấm tự động được. Clip là **mô phỏng**, chỉ minh hoạ, không phải kết quả thí nghiệm A hay B.

Không tải dữ liệu, không cần mạng, không cần ROS. Làm lần lượt TN A và TN B trên CPU laptop. Khi cần tạo lại kết quả, xem [hướng dẫn chạy lại](SUBMISSION.md#chạy-lại-sau-khi-sửa-code).

> [!IMPORTANT]
> - **Ghi dự đoán trước khi chạy.** `run_all.py` không chạy thí nghiệm A hay B khi chưa có dự đoán tương ứng. Dự đoán không sửa được sau khi thí nghiệm đã có kết quả. Đoán sai vẫn được điểm, miễn là bạn giải thích được vì sao sai.
> - **Chọn trên seed tuning, báo trên seed eval.** Mỗi thí nghiệm chọn cấu hình trên 5 seed tuning rồi chỉ chạy đúng cấu hình đó trên 5 seed eval.
> - **Mọi câu xếp hạng phải nêu metric và điều kiện.** Ví dụ theo mẫu: "ở `v_ref` 0,6 m/s, `l_d` `<...>` m, `<planner X>` tới đích .../5 với thời gian TB ... s, còn `<planner Y>` ...". Câu "planner X tốt hơn planner Y" không có hai thứ đó nên không được điểm.
> - Lấy số đo thực nghiệm từ `results.json` và `results/*.csv` do code của bạn sinh ra. Với phép tính tay, ghi công thức và tham số đã dùng. Mọi kết quả là **mô phỏng**, không suy ra cho robot thật.

> Đây là tài liệu hỗ trợ học tập của Track 4. Các ngưỡng là khuyến nghị cho buổi lab, không phải yêu cầu đánh giá chính thức của chương trình.

## Lịch 3 giờ

```mermaid
flowchart LR
    S["0:00 Cài đặt<br/>check"] --> K["0:10 Tay máy + lưới<br/>TODO 1–2 · arm"]
    K --> P["0:40 A*, RRT*, làm mượt<br/>TODO 3–5"]
    P --> C["1:25 Pure pursuit + vòng kín<br/>TODO 6–7"]
    C --> A["TN A · Ma trận<br/>predict A → matrix"]
    A --> B["2:00 TN B · Bản đồ pha<br/>predict B → phase"]
    B --> D["2:15 Thảo luận 10′<br/>diffusion planner"]
    D --> R["2:25 Báo cáo<br/>verify.py --rerun"]
```

Mốc tự kiểm từng chặng nằm trong [CHECKPOINTS.md](CHECKPOINTS.md).

## Bước 0 · Cài đặt (10 phút)

Fork và clone theo [Bước 0 ở README gốc](../../README.md#bắt-đầu). Từ gốc fork, chạy khối cài đặt theo hệ điều hành. Sau khi cài xong, chạy các lệnh Python của bài bên trong `src/robot/`.

### Bash trên macOS hoặc Linux

```bash
cd src/robot
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py check --mssv 2xxxxxxx
```

### Windows PowerShell

```powershell
cd src/robot
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_all.py check --mssv 2xxxxxxx
```

Trên PowerShell, dùng `.\.venv\Scripts\python.exe` thay cho `python` ở các lệnh tiếp theo nếu bạn chưa kích hoạt môi trường. Nếu đầu ra tiếng Việt lỗi khi lưu log, đặt `$env:PYTHONUTF8 = "1"` trong terminal rồi chạy lại.

`check` in phiên bản Python, numpy, seed của bạn và từng TODO đã chạy được hay chưa. Trên bản đề, mọi TODO có nhãn `[todo]` là đúng. Thay `2xxxxxxx` bằng MSSV của bạn. **Dùng cùng một MSSV cho mọi lệnh**, vì seed của bạn sinh từ MSSV.

## Danh sách TODO

Mọi TODO nằm trong `robot_lab/solution.py`, giữa `# BEGIN TODO n` và `# END TODO n`. Có 10 khối code cho 7 TODO và 1 khối bonus. Docstring của mỗi hàm ghi công thức, đơn vị và kiểu trả về. Lưới đánh chỉ số `occ[i, j]` với `i` theo x, `j` theo y (xem `world.GridSpec`).

| TODO | Hàm | Việc cần làm | Test |
|---|---|---|---|
| 1 | `fk_2link`, `ik_2link` | Động học thuận của tay 2 khâu (`l1 = 0,4`, `l2 = 0,3` m). Động học ngược giải tích: luật cos cho `q2`, `elbow_up` chọn nghiệm `q2 ≤ 0`, trả `None` khi ngoài tầm với | `python -m pytest -k todo1` |
| 2 | `inflate_grid`, `scan_to_grid` | Làm phồng mỗi ô bị chiếm bằng một đĩa bán kính `radius`. Đổi lượt quét LiDAR (tia có `range < max_range`) thành ô bị chiếm trong hệ toạ độ thế giới, cộng vào lưới cũ mà không sửa nó, rồi làm phồng | `python -m pytest -k todo2` |
| 3 | `astar` | A* 8 hướng, chi phí 1 / √2, heuristic chấp nhận được, không cắt góc qua ô bị chặn. Trả về đường và số ô đã lấy ra khỏi hàng đợi | `python -m pytest -k todo3` |
| 4 | `rrt_star` | RRT*: lấy mẫu có thiên về đích, steer tối đa `step`, **chọn cha** trong bán kính `radius`, **nối lại** hàng xóm, chạy tiếp sau khi chạm đích lần đầu. Chỉ dùng `rng` được truyền vào | `python -m pytest -k todo4` |
| 5 | `shortcut`, `path_curvature` | Cắt tắt ngẫu nhiên khi đoạn thẳng nối hai điểm còn trống, giữ nguyên hai đầu. Độ cong Menger có dấu (dương khi rẽ trái) trên đường đã lấy mẫu lại | `python -m pytest -k todo5` |
| 6 | `pure_pursuit` | Chỉ số điểm gần nhất chỉ tiến, không lùi. Điểm đích cách robot ít nhất `l_d`. Quay tại chỗ khi điểm đích ở phía sau. Khi `ω` vượt `w_max` thì kẹp `ω` và giảm `v` để giữ nguyên bán kính quay | `python -m pytest -k todo6` |
| 7 | `navigate` | Vòng kín 20 Hz: `pure_pursuit` → `unicycle_step`, dừng khi tới đích, va chạm hoặc hết giờ, giảm tốc khi gần đích | `python -m pytest -k todo7` |
| Bonus | `navigate_replan` | Đi từ đầu tới đích **không có bản đồ**: quét LiDAR, cộng vào lưới bằng `scan_to_grid` của bạn, lập kế hoạch bằng `astar` của bạn, lập lại kế hoạch mỗi giây | `python -m pytest -k bonus` |

`robot_lab/world.py` (given) lo phòng, hành lang, LiDAR, va chạm và bước unicycle. `robot_lab/experiments.py` (given) ghép planner của bạn với controller của bạn và tính số đo.

Chạy toàn bộ test: `python -m pytest -q`. Test bonus tự `skip` khi bạn chưa làm bonus.

## Bước 1 · Tay máy và lưới chiếm chỗ (30 phút)

1. Làm TODO 1, chạy `python -m pytest -k todo1`, rồi `python run_all.py arm --mssv 2xxxxxxx`. Lệnh này thử IK → FK trên 200 điểm ngẫu nhiên: số điểm với tới được phải đúng bằng số điểm nằm trong vành khuyên `|l1 − l2| ≤ r ≤ l1 + l2`, sai số FK gần 0.
2. Tính tay: điểm `(0,5; 0,2)` có mấy nghiệm IK? Hai nghiệm khác nhau thế nào?
3. Làm TODO 2, chạy `python -m pytest -k todo2`. Câu hỏi: với ô lưới 0,05 m và bán kính làm phồng 0,25 m (bán kính robot 0,2 m cộng biên 0,05 m), một vật cản dạng điểm chiếm bao nhiêu ô sau khi làm phồng? Vì sao làm phồng bằng bán kính robot thì planner được coi robot như một điểm?

## Bước 2 · A*, RRT*, làm mượt (45 phút)

1. Làm TODO 3, 4, 5. Chạy `python -m pytest -k "todo3 or todo4 or todo5"`.
2. Đọc `experiments.plan`: nó chạy planner của bạn trên lưới đã làm phồng của bản đồ đã biết và ghi `plan_time_ms`, `planned_length`, `max_abs_curvature`, `n_expanded` (A*) hoặc `n_nodes` (RRT*).
3. Câu hỏi để nghĩ trước TN A: đường A* thô đi theo tâm các ô, rẽ 45° hay 90°. Robot vi sai phải làm gì ở mỗi góc đó? Làm mượt thay đổi độ cong lớn nhất và khoảng cách tới vật cản thế nào?

## Bước 3 · Pure pursuit, vòng kín, TN A (35 phút)

1. Làm TODO 6, 7. Chạy `python -m pytest -k "todo6 or todo7"`, rồi `python -m pytest -q`: mọi test TODO PASS.
2. Ghi dự đoán **có cơ chế**, rồi chạy thí nghiệm A:

   ```bash
   python run_all.py predict A "Mình đoán ... vì ..." --mssv 2xxxxxxx
   python run_all.py matrix --mssv 2xxxxxxx
   ```

   - `matrix` chạy 4 planner × 3 khoảng nhìn trước trên 5 phòng tuning (60 lượt), ở `v_ref` 0,6 m/s.
   - Nó chọn cặp (planner, `l_d`) theo thứ tự: tỉ lệ tới đích cao nhất, rồi thời gian TB của các lượt tới đích nhỏ nhất (`experiments.choose`).
   - Rồi chạy **chỉ** cặp đó trên 5 phòng eval.
   - Bảng in ra: tới đích / va chạm / thời gian TB (s) / CTE rms (m) / khoảng hở nhỏ nhất (m) / thời gian lập kế hoạch (ms) / độ cong. Kết quả ghi vào `results/matrix.csv`.

Gợi ý dự đoán A. Nghĩ xem `l_d` ảnh hưởng thế nào tới cách robot bám đường khi đường đi gần vật cản, và đường của A*, RRT* (thô hay làm mượt) khác nhau ở đâu. Cặp nào thắng, ở `v_ref` 0,6 m/s, theo metric nào?

## Bước 4 · TN B · câu hỏi mở (15 phút)

TN B **không có đáp án đúng định sẵn**. Coach cũng không biết trước ranh giới chính xác cho seed của bạn. Việc của bạn là đo, mô tả hình dạng ranh giới và đưa ra một giả thuyết cơ chế, rồi tự nêu cách kiểm giả thuyết đó.

```bash
python run_all.py predict B "Mình đoán ranh giới nằm ở ... vì ..." --mssv 2xxxxxxx
python run_all.py phase --mssv 2xxxxxxx
```

- `phase` chạy 7 khoảng nhìn trước (0,2 → 1,4 m) × 6 bề rộng hành lang (0,6 → 1,6 m) × 5 hành lang tuning (210 lượt).
- Đường tham chiếu là **tâm hành lang**, nên thí nghiệm này chỉ đo controller, không đo planner.
- Mỗi bề rộng chọn một `l_d` trên seed tuning rồi kiểm trên seed eval.
- Bảng in ra là lưới "số lượt tới đích / 5" theo `W × l_d`. Kết quả ghi vào `results/phase.csv`.
- Thêm `--astar` để chạy cùng lưới với đường A* của bạn thay cho tâm hành lang: ranh giới có dịch chuyển không?

Câu hỏi báo cáo: mô tả ranh giới bằng một quan hệ gần đúng giữa `l_d` và `W`, giải thích bằng hình học của pure pursuit ở góc hành lang (có ít nhất một phép tính), rồi nêu ít nhất một trường hợp quan hệ đó có thể sai (tốc độ khác, góc gắt hơn, đường A* thay cho tâm).

## Thảo luận 10 phút · diffusion planner (2:15)

Không code. Đọc [READING.md](../../docs/READING.md), mục 1, và thảo luận theo nhóm: planner học từ dữ liệu (diffusion) vẫn sinh ra một đường hay một chuỗi waypoint cho controller bám. Kết quả TN A và TN B của bạn có còn đúng khi đổi planner không? Trả lời ngắn trong mục "Giới hạn" của báo cáo.

## Câu hỏi báo cáo

Chép [mẫu Robot](../../report/individual/ROBOT-template.md) thành `report/individual/<MSSV>_<HoTen>.md` ở gốc repo. Mỗi câu trả lời dẫn số từ file kết quả.

1. **Tay máy và lưới.** Số điểm với tới được trên 200, sai số FK. Số ô một vật cản điểm chiếm sau khi làm phồng.
2. **Planner × controller (TN A).** Bảng 4 planner × 3 `l_d` với tỉ lệ tới đích, va chạm, thời gian TB, khoảng hở nhỏ nhất. Cặp được chọn và số trên seed eval. So thời gian lập kế hoạch A* và RRT*. **Cơ chế**: vì sao một số cặp va chạm. Dự đoán A đúng hay sai.
3. **Câu hỏi mở (TN B).** Lưới tới đích theo `W × l_d`. Quan hệ gần đúng của ranh giới, cơ chế hình học, `l_d` chọn cho mỗi bề rộng và kết quả trên seed eval. Dự đoán B đúng hay sai.
4. **Giới hạn.** Ba giới hạn cụ thể, trong đó có "chỉ là mô phỏng", "chỉ một tốc độ 0,6 m/s", và câu trả lời thảo luận diffusion planner.
5. **Bonus (nếu làm).** Tỉ lệ tới đích khi tự dựng bản đồ từ LiDAR ở các mức nhiễu, so với khi có bản đồ. Phân tích ít nhất một lượt hỏng.

## Bonus (tối đa +10, tổng tối đa 100)

| Bonus | Điểm | Cách chạy |
|---|---|---|
| **Lập lại kế hoạch trên bản đồ tự dựng** (`navigate_replan`) | +5 | `python run_all.py noise --mssv ...` chạy robot không có bản đồ trên 5 phòng tuning ở 4 mức nhiễu LiDAR (0 / 0,02 / 0,05 / 0,1 m). Báo cáo so với TN A và phân tích một lượt hỏng |
| **Ranh giới với đường A*** | +3 | `python run_all.py phase --astar --mssv ...`. Báo cáo so ranh giới khi bám tâm hành lang và khi bám đường A* |
| Trình bày | +2 | Biểu đồ vẽ từ `results/*.csv` (ví dụ heatmap tới đích theo `W × l_d`), có nhãn trục, đơn vị, chú thích |

Các bonus cộng dồn nhưng tổng bonus tối đa +10, tổng điểm tối đa 100.

## Lệnh tóm tắt

Chạy từng lệnh từ `src/robot/` khi đã làm xong TODO tương ứng. Thay `2xxxxxxx` bằng MSSV và viết dự đoán của bạn trong dấu ngoặc kép trước mỗi thí nghiệm.

```sh
python run_all.py check --mssv 2xxxxxxx
python run_all.py arm --mssv 2xxxxxxx
python run_all.py predict A "Dự đoán của bạn cho TN A" --mssv 2xxxxxxx
python run_all.py matrix --mssv 2xxxxxxx
python run_all.py predict B "Dự đoán của bạn cho TN B" --mssv 2xxxxxxx
python run_all.py phase --mssv 2xxxxxxx
python -m pytest -q
```

Sau khi điền báo cáo, chạy `python verify.py --rerun`. Xem [các lệnh bonus](#bonus-tối-đa-10-tổng-tối-đa-100) nếu làm thêm.

Lệnh dự đoán và các lượt chạy thí nghiệm được ghi vào `results/runs.csv` (thời điểm, lệnh, commit git, kết quả). Coach dùng file này để xem thứ tự bạn đã chạy.

## Bản đồ thư mục

```text
src/robot/
  robot_lab/
    solution.py      TODO 1–7 và bonus (file bạn sửa)
    world.py         phòng, hành lang, LiDAR, va chạm, unicycle 20 Hz (given)
    experiments.py   plan, run_matrix, phase_map, choose, noise_sweep (given)
  run_all.py         chạy thí nghiệm, ghi results.json và results/*.csv (given)
  tests/test_todos.py
  verify.py          kiểm bài trước khi nộp (given)
```

## Nguồn

- Hart, Nilsson, Raphael 1968 (A*); Karaman, Frazzoli 2011 (RRT*); Coulter 1992 (pure pursuit); Elfes 1989 (lưới chiếm chỗ); Lynch, Park 2017, *Modern Robotics* (động học tay máy); Janner 2022, Chi 2023 (diffusion planner). Danh mục đầy đủ trong [READING.md](../../docs/READING.md).

## Góp ý bài lab (30 giây)

- **L3:** mở [Form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform), chọn **Track 4** và **L3 · Day25**.
- **L4:** gửi góp ý qua kênh lớp, ghi **L4 · Day25 · Track 4 · Planning & Control · Robot**.
