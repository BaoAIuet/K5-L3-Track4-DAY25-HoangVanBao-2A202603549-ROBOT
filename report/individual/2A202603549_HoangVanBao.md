# Báo cáo Day 25 · Lập kế hoạch và điều khiển · Nhánh Robot

- Họ tên: Hoàng Văn Bảo
- MSSV: 2A202603549
- Repo: https://github.com/BaoAIuet/K5-L3-Track4-DAY25-HoangVanBao-2A202603549-ROBOT

Mọi số đo lấy từ `src/robot/results.json` và `src/robot/results/*.csv` (mỗi thí nghiệm chạy đúng **một lần**: `attempt = 1` cho `arm`, `matrix`, `phase`, `noise`; xem `results/runs.csv`). Mọi kết quả là mô phỏng numpy 2D của lab (robot tròn bán kính 0,2 m, unicycle 20 Hz, không trượt bánh, biết chính xác vị trí), không suy ra cho robot thật. Seed tuning được viết tắt T0…T4 và seed eval E0…E4 theo thứ tự trong `results.json` (ví dụ T1 = 2549724286498919071, T3 = 3653436669196954818, T4 = 17422261179075051706).

## 0. Dự đoán so với kết quả

| TN | Dự đoán (chép từ `results.json`, rút gọn) | Kết quả đo | Đúng / sai | Vì sao |
|---|---|---|---|---|
| A | "Ở v_ref 0,6 m/s, l_d 0,3 m cho tỉ lệ tới đích cao nhất (5/5) với cả 4 planner, còn l_d 1,0 m va chạm nhiều nhất, nặng nhất với A* thô … Làm mượt bỏ bớt góc nhưng đoạn thẳng mới vẫn sát biên nên chỉ giảm một phần va chạm … Cặp được chọn: A*+làm mượt hoặc RRT*+làm mượt ở l_d 0,3 m (thời gian TB ~10–12 s). RRT* chậm hơn A* khoảng 20–50 lần (~100 ms so với ~2–5 ms)." | Ở `v_ref` 0,6 m/s trên 5 seed tuning: `l_d` 0,3 m tới đích 5/5 với cả 4 planner; `l_d` 1,0 m tới đích 3/5 (A*, A*+làm mượt) và 4/5 (RRT*, RRT*+làm mượt). Chọn **A* + làm mượt, `l_d` 0,3 m** (thời gian TB 12,97 s). RRT* lập kế hoạch trung vị 110,3 ms so với 4,2 ms của A* (≈ 26 lần). | Phần lớn **đúng**; sai ở hai chỗ: (1) làm mượt **không** giảm va chạm của A* (A* và A*+làm mượt cùng 1 va chạm ở `l_d` 0,6 m và 2 va chạm ở `l_d` 1,0 m); (2) thời gian TB 12,97 s, dài hơn khoảng 10–12 s đã đoán. | (1) `shortcut` kiểm đoạn thẳng trên lưới đã làm phồng, nên đoạn thẳng mới chạy **dọc** mép biên 0,05 m suốt chiều dài và gặp nhau ở đỉnh nhọn, không xa vật cản hơn đường A* thô (xem mục 2). (2) Đường lập kế hoạch ở seed tuning dài 5,04–9,48 m (A*+làm mượt), cộng thời gian quay tại chỗ lúc xuất phát và giảm tốc gần đích; mình đã ước lượng theo phòng ngắn hơn. |
| B | "Ranh giới có dạng l_d_max ≈ W − 0,2 m, tăng tuyến tính theo W: W 0,6 m chỉ l_d ≤ 0,4 m tới đích 5/5, W 1,0 m tới l_d ≈ 0,8 m, W ≥ 1,4 m mọi l_d từ 0,2 đến 1,4 m đều tới đích … robot va chạm khi độ lệch vượt W/2 − 0,2 m … choose sẽ chọn l_d lớn nhất còn 5/5 … Với đường A* ranh giới dịch sang l_d nhỏ hơn." | Ở `v_ref` 0,6 m/s: `l_d` lớn nhất còn 5/5 là 0,4 / 0,6 / 0,8 / 1,0 / 1,2 / 1,4 m cho `W` = 0,6 / 0,8 / 1,0 / 1,2 / 1,4 / 1,6 m, tức đúng `W − 0,2 m`. Ở `W` 1,4 m, `l_d` 1,4 m chỉ 4/5 (T4 va chạm). `l_d` chọn tăng theo `W` trừ `W` 1,6 m (chọn 1,2 m, không phải 1,4 m). Trên đường A*, chỉ `l_d` 0,2 m còn tới đích ổn định ở mọi bề rộng. | **Đúng** về hình dạng và hệ số; **sai** chi tiết ở `W` = 1,4 m (không phải mọi `l_d` đều 5/5) và ở `l_d` chọn cho `W` = 1,6 m. Dịch chuyển với đường A* **đúng hướng nhưng mạnh hơn nhiều** so với dự đoán. | `W` 1,4 m: hành lang T4 có góc 101,2°, góc gắt hơn làm ngưỡng nhỏ hơn (phép tính ở mục 3). `W` 1,6 m: `l_d` 1,4 m chậm hơn 1,2 m (18,14 s so với 18,07 s) vì robot bắt đầu giảm tốc khi còn cách đích `l_d`. Đường A* đi sát góc trong với biên cố định 0,05 m, nên ngưỡng không còn phụ thuộc `W`. |

Ghi chú quy trình: trước khi ghi dự đoán, mình chạy thử code trên các seed **không thuộc** seed tuning/eval (101–105) để kiểm tra code chạy đúng và đo thời gian. Lần chạy thử đó có ảnh hưởng tới các con số trong dự đoán. Mình không dùng seed tuning hay eval để chọn hay chỉnh tham số nào.

## 1. Tay máy và lưới chiếm chỗ

- `arm`: **117/200** điểm với tới được, sai số FK lớn nhất **3,78e-16 m** (`arm.ok = true`). Số điểm kỳ vọng theo vành khuyên `|l1 − l2| = 0,1 m ≤ r ≤ l1 + l2 = 0,7 m`: **117**, khớp.
- Điểm `(0,5; 0,2)`: `r² = 0,29`, `cos q2 = (r² − l1² − l2²)/(2 l1 l2) = (0,29 − 0,16 − 0,09)/0,24 = 0,1667`, nên `q2 = ±arccos(0,1667) = ±1,4033 rad (±80,41°)`. Vì `0,1 < r = 0,539 < 0,7` nên có **2 nghiệm IK**, đối xứng qua đường thẳng gốc → đích:
  - khuỷu trên (`elbow_up`, `q2 ≤ 0`): `(q1, q2) = (0,9620; −1,4033)` rad = (55,12°; −80,41°);
  - khuỷu dưới: `(q1, q2) = (−0,2010; 1,4033)` rad = (−11,52°; 80,41°).
  Với `q1 = atan2(y, x) − atan2(l2 sin q2, l1 + l2 cos q2)` và `atan2(0,2; 0,5) = 0,3805` rad. Hai nghiệm có `q2` trái dấu và chênh nhau ở `q1` đúng `2·0,5815 = 1,163` rad. FK của cả hai ra lại đúng `(0,5; 0,2)`.
- Một vật cản điểm sau khi làm phồng 0,25 m trên lưới 0,05 m: bán kính = 0,25/0,05 = 5 ô, chiếm mọi ô có `di² + dj² ≤ 25`. Đếm theo hàng: `di = 0` có `|dj| ≤ 5` (11 ô), `di = ±1` có `dj² ≤ 24` (9 ô), `di = ±2` có `dj² ≤ 21` (9 ô), `di = ±3` có `dj² ≤ 16` (9 ô), `di = ±4` có `dj² ≤ 9` (7 ô), `di = ±5` có `dj = 0` (1 ô) → `11 + 2·(9 + 9 + 9 + 7 + 1) = ` **81 ô**. Code cho cùng số này (`inflate_grid` trên lưới chỉ có một ô bị chiếm). Con số này gần diện tích đĩa `π·5² ≈ 78,5` ô. Làm phồng bằng bán kính robot (cộng 5 cm) biến bài toán "đĩa bán kính 0,2 m không chạm vật cản" thành "điểm tâm robot không vào ô bị chiếm" (không gian cấu hình), nên planner được coi robot như một điểm.

## 2. Planner × controller (TN A)

Seed tuning, `v_ref` = 0,6 m/s. Mỗi ô: tới đích / va chạm (trên 5), thời gian TB của lượt tới đích (s). Biểu đồ: `src/robot/figures/matrix.png`.

| Planner | `l_d` = 0,3 m | `l_d` = 0,6 m | `l_d` = 1,0 m | Lập kế hoạch (ms, trung vị) | Độ cong lớn nhất (1/m, trung vị) |
|---|---|---|---|---|---|
| A* | 5/0, 13,30 s | 4/1, 12,69 s | 3/2, 13,33 s | 4,2 | 12,83 |
| A* + làm mượt | 5/0, 12,97 s | 4/1, 13,30 s | 3/2, 13,18 s | 7,8 | 1,02 |
| RRT* | 5/0, 13,06 s | 5/0, 13,46 s | 4/1, 14,52 s | 110,3 | 4,82 |
| RRT* + làm mượt | 5/0, 12,98 s | 5/0, 13,42 s | 4/1, 14,51 s | 111,8 | 3,47 |

![TN A: số lượt tới đích và khoảng hở nhỏ nhất theo planner và l_d](../../src/robot/figures/matrix.png)

- Cặp được chọn trên seed tuning (metric: tỉ lệ tới đích, rồi thời gian TB; `v_ref` 0,6 m/s): **A* + làm mượt, `l_d` = 0,3 m**. Cặp này hơn RRT* + làm mượt ở `l_d` 0,3 m chỉ **0,01 s** (12,97 s so với 12,98 s), nên lựa chọn này gần như hoà, không phải A*+làm mượt vượt trội. Trên 5 seed eval: tới đích **5/5**, thời gian TB **15,44 s**, CTE rms trung vị **0,022 m**, khoảng hở nhỏ nhất **0,052 m** (va chạm 0/5). Thời gian eval dài hơn tuning (15,44 s so với 12,97 s) vì phòng eval có đường dài hơn (đường lập kế hoạch 7,17–12,89 m so với 5,04–9,48 m ở tuning), không phải vì controller kém đi. Khoảng hở 0,052 m gần đúng bằng biên làm phồng 0,05 m.
- Thời gian lập kế hoạch (wall-clock, cùng laptop, trung vị 5 seed tuning): A* 4,2 ms (`n_expanded` trung vị 1212 ô, từ 99 đến 5796), RRT* 110,3 ms (`n_nodes` trung vị 995 nút, từ 960 đến 1016) → RRT* chậm hơn khoảng 110,3/4,2 ≈ **26 lần**. A* dừng ngay khi lấy đích ra khỏi hàng đợi; ở phòng dễ (T0, T4) chỉ mở khoảng 100 ô. RRT* luôn chạy đủ 1500 vòng (tiếp tục sau lần chạm đích đầu tiên) và mỗi vòng gọi kiểm tra đoạn thẳng cho chọn cha và nối lại. Làm mượt thêm 3,6 ms cho A* (7,8 so với 4,2 ms) và giảm độ cong lớn nhất trung vị từ 12,83 xuống 1,02 1/m. Đường A* thô có góc 45° giữa các ô; độ cong Menger tại một góc 45° với khoảng lấy mẫu 0,05 m là `2 sin(135°)/|ac| = 2·0,707/(2·0,05·sin 67,5°) = 15,3 1/m`, khớp với giá trị lớn nhất đo được 15,04 1/m ở T1.
- **Cơ chế của các lượt va chạm** (8 lượt va chạm trên 60 lượt tuning, tất cả ở `l_d` ≥ 0,6 m; ở `l_d` 0,3 m không có lượt nào):
  1. *Cắt góc tăng theo `l_d`.* Planner chỉ chừa biên 0,25 − 0,2 = **0,05 m** giữa thân robot và vật cản. Pure pursuit nhắm điểm cách `l_d` trên đường, nên ở một góc lệch θ robot đi gần theo dây cung nối hai điểm trên hai cạnh góc. Dây cung dài `l_d` cách đỉnh góc `(l_d/2)·tan(θ/2)` về phía trong. Với góc 45° (A* thô) dây cung lệch `0,207·l_d`, tức 0,06 / 0,12 / 0,21 m ở `l_d` = 0,3 / 0,6 / 1,0 m. Ở `l_d` ≥ 0,6 m độ lệch lớn hơn biên 0,05 m hơn 2 lần. Số đo khớp với cơ chế này: CTE rms trung vị của A* tăng 0,028 → 0,064 → 0,115 m khi `l_d` = 0,3 → 0,6 → 1,0 m. Khoảng hở nhỏ nhất (thấp nhất qua 5 seed) giảm từ +0,056 m xuống −0,003 m và −0,013 m (âm là va chạm).
  2. *Ví dụ cụ thể, T1, A* thô:* ở `l_d` 0,3 m robot tới đích sau 17,50 s, khoảng hở nhỏ nhất 0,056 m, CTE lớn nhất 0,132 m. Ở `l_d` 0,6 m robot va chạm lúc 7,60 s sau 4,08 m trên đường dài 10,16 m, khoảng hở −0,003 m, CTE lớn nhất 0,230 m. Cùng một đường, chỉ đổi `l_d`, nên nguyên nhân là controller cắt góc chứ không phải planner.
  3. *Làm mượt không cứu A*.* Ở T3, A* thô `l_d` 0,6 m tới đích (khoảng hở 0,013 m), còn A*+làm mượt `l_d` 0,6 m va chạm lúc 9,30 s (khoảng hở −0,008 m). Đường làm mượt ở T3 có độ cong lớn nhất **14,71 1/m**, còn **cao hơn** A* thô (12,83 1/m). Cắt tắt ngẫu nhiên thay bậc thang bằng các đoạn thẳng dài nằm đúng trên mép vùng cấm và gặp nhau ở đỉnh nhọn ngay cạnh vật cản, nên robot cắt góc ở đúng chỗ không còn biên.
  4. *RRT* ít va chạm hơn ở `l_d` 0,6 m* (0/5 so với 1/5 của A*): nút RRT* nằm ngẫu nhiên, không bám sát mép làm phồng như tâm ô của A*, nên khoảng hở nhỏ nhất ở `l_d` 0,6 m là +0,019 m (RRT*) so với −0,003 m (A*).
  5. *Quay tại chỗ lúc xuất phát.* Robot bắt đầu đứng yên với yaw ngẫu nhiên. Nó quay tại chỗ chỉ tới khi `|α| ≤ 90°` rồi chạy cung bán kính `v/ω = 0,6/2 = 0,3 m`, nên lệch ngang tới khoảng 0,3 m ở đầu đường. Đây là cơ chế hỏng của bonus (mục 5) khi có vật cản gần điểm xuất phát.

## 3. Câu hỏi mở: khoảng nhìn trước × bề rộng hành lang (TN B)

Seed tuning, đường tham chiếu = tâm hành lang, `v_ref` = 0,6 m/s. Mỗi ô: số lượt tới đích trên 5 (mọi lượt không tới đích đều là `collision`). Biểu đồ: `src/robot/figures/phase_heatmap.png`.

| `W` (m) \ `l_d` (m) | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 | 1,2 | 1,4 | `l_d` chọn | Eval |
|---|---|---|---|---|---|---|---|---|---|
| 0,6 | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0,4 m | 5/5 |
| 0,8 | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 0,6 m | 5/5 |
| 1,0 | 5 | 5 | 5 | 5 | 0 | 0 | 0 | 0,8 m | 5/5 |
| 1,2 | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 1,0 m | 5/5 |
| 1,4 | 5 | 5 | 5 | 5 | 5 | 5 | 4 | 1,2 m | 5/5 |
| 1,6 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 1,2 m | 5/5 |

Eval (5 hành lang eval, `l_d` đã chọn, `v_ref` 0,6 m/s): thời gian TB 19,40 / 19,14 / 18,92 / 18,67 / 18,50 / 18,50 s và khoảng hở nhỏ nhất 0,010 / 0,046 / 0,051 / 0,033 / 0,030 / 0,130 m cho `W` = 0,6 / 0,8 / 1,0 / 1,2 / 1,4 / 1,6 m.

![TN B: số lượt tới đích theo W × l_d, bám tâm hành lang và bám đường A*](../../src/robot/figures/phase_heatmap.png)

- **Quan hệ gần đúng của ranh giới** (ở `v_ref` 0,6 m/s, góc 60–110°): robot tới đích 5/5 khi **`l_d ≤ W − 0,2 m`** và va chạm 5/5 khi **`l_d ≥ W`** với mọi `W` từ 0,6 đến 1,2 m. Ví dụ: `W` 1,0 m có `l_d` 0,8 m 5/5 còn `l_d` 1,0 m 0/5; `W` 0,6 m có `l_d` 0,4 m 5/5 còn `l_d` 0,6 m 0/5. Vậy ngưỡng `l_d* ≈ W − 0,1 m (± 0,1 m)`, tăng tuyến tính với hệ số khoảng 1. Ranh giới rất sắc: không có ô "một phần" nào trừ `W` 1,4 m, `l_d` 1,4 m (4/5). Hiệu ứng cũng thấy ở khoảng hở: tại `W` 1,0 m, khoảng hở nhỏ nhất giảm 0,233 → 0,211 → 0,146 → 0,064 → −0,017 m khi `l_d` = 0,2 → 1,0 m.
- **Giải thích hình học.** Tâm robot phải ở trong dải rộng `W − 2·0,2` quanh tâm hành lang, tức cách tâm tối đa `m = W/2 − 0,2` m. Ở một góc lệch θ, mép trong của dải này cách đỉnh góc `m / cos(θ/2)` theo đường phân giác. Pure pursuit đi gần theo dây cung dài `l_d` nối hai điểm cách đỉnh `s = l_d / (2 cos(θ/2))` trên hai cạnh, và dây cung này cách đỉnh `s·sin(θ/2)`. Robot chạm tường khi `s·sin(θ/2) > m / cos(θ/2)`, tức là

  **`l_d* = 2m / sin(θ/2) = (W − 0,4) / sin(θ/2)`.**

  Với góc 90° điển hình (sin 45° = 0,707): `l_d* = 1,41·(W − 0,4)`, cho 0,57 / 0,85 / 1,13 / 1,41 m ở `W` = 0,8 / 1,0 / 1,2 / 1,4 m. Mỗi giá trị nằm giữa `l_d` lớn nhất còn 5/5 và `l_d` đầu tiên bị 0/5 trong bảng (ví dụ `W` 1,0 m: 0,8 < 0,85 < 1,0). Ở `W` 1,4 m với `l_d` 1,4 m, hành lang T4 có góc gắt nhất 101,2°: `l_d* = 1,0 / sin(50,6°) = 1,30 m < 1,4 m`, nên dự đoán va chạm. Đúng là T4 là lượt duy nhất va chạm trong ô đó (lúc 6,45 s, khoảng hở −0,020 m). Mô hình dây cung là **chặn trên** của độ cắt góc, vì cung thật của pure pursuit tiếp tuyến với hướng robot nên phình ra ngoài dây cung. Do đó mô hình thận trọng hơn thực tế: ở `W` 0,6 m nó cho `l_d* = 0,28 m`, nhưng `l_d` 0,4 m vẫn tới 5/5 với khoảng hở chỉ 0,011 m. Tương tự, T0 có góc 104,5° vẫn qua `W` 1,4 m, `l_d` 1,4 m với khoảng hở 0,008 m.
- **Khi nào quan hệ này có thể sai, và kiểm thế nào:**
  1. *Đường A* thay cho tâm hành lang (đã đo, bonus `--astar`).* Quan hệ sụp hẳn: ở `v_ref` 0,6 m/s chỉ `l_d` 0,2 m còn tới đích ổn định (29/30 lượt qua 6 bề rộng). `l_d` 0,4 m còn 14/30 và `l_d` ≥ 0,6 m gần như 0 (chỉ 1/5 ở `W` 1,6 m). A* trên lưới làm phồng 0,25 m đi sát góc trong, nên biên `m` chỉ còn khoảng 0,05 m **bất kể W**. Khi đó công thức cho `l_d* = 2·0,05/sin 45° ≈ 0,14 m`, không phụ thuộc `W`, khớp với ranh giới thẳng đứng trong hình bên phải. Đường A* ngắn hơn nên khi tới đích thì nhanh hơn: `W` 1,6 m, `l_d` 0,2 m mất 15,62 s so với 20,50 s khi bám tâm hành lang.
  2. *Tốc độ cao hơn (chưa đo).* Ở `v_ref` 0,8 m/s, giới hạn `ω ≤ 2 rad/s` và gia tốc góc 6 rad/s² làm robot trễ hơn ở góc, nên ngưỡng có thể dịch về `l_d` nhỏ hơn. Ngược lại, `l_d` quá nhỏ làm `ω = 2v sin α / L` bị kẹp nhiều hơn. Cách kiểm: gọi `experiments.phase_map(seeds_tuning, v_ref=0.8)` trong một script riêng (không sửa lưới bắt buộc), so ô ranh giới với bảng trên và ghi rõ là thí nghiệm thêm.
  3. *Góc gắt hơn 110°.* Công thức cho `l_d*` giảm theo `1/sin(θ/2)` khi θ tăng (θ = 150° → `l_d* = 1,04·(W − 0,4)`). Cách kiểm: tạo `corridor_world(seed, W, turn_deg=(140, 150))` và chạy `navigate` trên cùng lưới `l_d`.
- **`l_d` chọn tăng theo `W`** (0,4 → 1,2 m), vì quy tắc `choose` lấy tỉ lệ tới đích trước, rồi thời gian. Trong vùng 5/5, thời gian giảm khi `l_d` tăng: 20,50 → 18,90 → 18,63 → 18,44 → 18,22 → 18,07 s ở `l_d` = 0,2 → 1,2 m. Có hai lý do. Thứ nhất, `l_d` lớn cắt góc nên quãng đường ngắn hơn. Thứ hai, `l_d` nhỏ làm `ω` bị kẹp: ví dụ `α` = 30°, `L` = 0,2 m cho `ω = 2·0,6·0,5/0,2 = 3 rad/s > 2`, nên `v` bị hạ còn `0,6·2/3 = 0,4 m/s` ở mỗi góc. Vì vậy `choose` luôn đẩy `l_d` sát ranh giới va chạm. Ngoại lệ: ở `W` 1,6 m chọn 1,2 m chứ không phải 1,4 m (18,07 s so với 18,14 s), vì robot giảm tốc khi còn cách đích dưới `l_d` (`v = v_ref·d/l_d`) nên `l_d` 1,4 m bắt đầu chậm sớm hơn. Hệ quả: các `l_d` chọn đều nằm sát ranh giới, và trên eval khoảng hở nhỏ nhất chỉ còn 0,010–0,051 m với `W` ≤ 1,4 m.

## 4. Giới hạn

1. **Chỉ là mô phỏng numpy 2D.** Pose biết chính xác, không trượt bánh, không trễ điều khiển, không động lực học, va chạm tính bằng SDF. Ranh giới sắc ở TN B (5/5 → 0/5 chỉ sau một bước 0,2 m) dựa vào việc robot lặp lại hoàn hảo. Robot thật có sai số định vị cỡ vài cm, trong khi biên ở TN A chỉ 0,05 m, nên các cặp "5/5" (khoảng hở eval 0,052 m) có thể va chạm ngoài đời.
2. **Chỉ một tốc độ `v_ref` = 0,6 m/s và chỉ 5 seed mỗi ô.** Độ phân giải tỉ lệ là 20%. Lựa chọn ở TN A hơn đối thủ chỉ 0,01 s (12,97 so với 12,98 s), tức là hoà trong sai số. Ranh giới TN B có thể dịch ở tốc độ khác (mục 3). Thời gian lập kế hoạch là wall-clock trên một máy, không tái lập chính xác.
3. **Quy tắc chọn chỉ dùng tới đích rồi thời gian, không dùng khoảng hở.** Kết quả là cấu hình được chọn luôn nằm sát ranh giới (TN B: khoảng hở eval 0,010 m ở `W` 0,6 m). Ngoài ra lưới `l_d` thô (bước 0,2–0,4 m), và biên làm phồng cố định 0,05 m quyết định phần lớn va chạm ở TN A, nên kết luận "`l_d` 0,3 m tốt nhất" chỉ đúng cho biên đó.

Thảo luận diffusion planner: một planner học từ dữ liệu (Janner 2022, Chi 2023) vẫn trả ra một chuỗi waypoint cho controller bám. Vì vậy cơ chế cắt góc của pure pursuit vẫn còn nguyên: ranh giới `l_d* ≈ (W − 0,4)/sin(θ/2)` chỉ phụ thuộc vào biên giữa đường và vật cản cùng độ gắt của góc, không phụ thuộc planner. Kết quả TN B (bám tâm hành lang) gần như không đổi. Kết quả TN A sẽ đổi theo **khoảng hở và độ cong** của đường diffusion. Nếu mô hình học từ demo đi giữa hành lang (biên lớn) thì `l_d` lớn hơn cũng an toàn. Nếu nó sinh đường sát vật cản như A* trên lưới làm phồng, hoặc đường có góc gấp không được kiểm va chạm, thì ranh giới sụp về `l_d` khoảng 0,2 m như ở thí nghiệm `--astar`. Cần đo lại khoảng hở nhỏ nhất và độ cong của đường sinh ra trước khi tái dùng `l_d` đã chọn.

## 5. Bonus

- **Bản đồ tự dựng + lập lại kế hoạch** (`navigate_replan`, `l_d` 0,6 m, `v_ref` 0,6 m/s, 5 seed tuning, lập lại kế hoạch mỗi 1 s, 180 tia LiDAR): tỉ lệ tới đích **3/5, 3/5, 3/5, 5/5** ở nhiễu 0 / 0,02 / 0,05 / 0,1 m (va chạm 2, 2, 2, 0). So với TN A ở cùng `l_d` 0,6 m và `v_ref` 0,6 m/s với bản đồ biết trước: A* 4/5, A*+làm mượt 4/5, RRT* 5/5, RRT*+làm mượt 5/5. Ở nhiễu 0, bản đồ tự dựng kém A* bản đồ biết trước một lượt (3/5 so với 4/5). Ở ba seed tới đích ở mọi mức nhiễu (T0, T2, T4), thời gian giống hệt nhau: 10,45 / 16,70 / 9,25 s. Ở các seed này bản đồ tự dựng đủ tốt, và thời gian chỉ nhanh hơn TN A A* `l_d` 0,6 m (10,45 / 16,70 / 9,35 s) ở T4.
- **Phân tích một lượt hỏng — T1, nhiễu 0:** `status = collision` lúc 7,40 s sau 3,96 m, khoảng hở nhỏ nhất −0,003 m, `n_replans` = 8, `map_hits` = 344 ô. Cùng seed này trong TN A (bản đồ biết trước, A* thô, `l_d` 0,6 m) cũng va chạm lúc 7,60 s sau 4,08 m với khoảng hở −0,003 m. Hai lượt hỏng ở cùng một góc, nên giả thuyết là lỗi **không đến từ bản đồ LiDAR** mà đến từ pure pursuit `l_d` 0,6 m cắt góc trên một đường A* chỉ chừa biên 0,05 m (cơ chế ở mục 2). Bằng chứng ngược chiều: ở nhiễu 0,1 m, cùng T1 lại tới đích sau 17,85 s với khoảng hở 0,020 m. Ở mức nhiễu đó `map_hits` tăng lên 1514 ô (gấp 4,4 lần), vì nhiễu ±0,1 m rải điểm chạm ra trước và sau bề mặt thật. Các điểm rơi gần robot hơn bề mặt làm vật cản "dày" thêm khoảng 0,1 m sau khi làm phồng, tức tương đương tăng biên làm phồng. A* nhờ đó đi xa vật cản hơn, đổi lại đường dài hơn (9,88 m so với khoảng 4 m tới điểm va chạm). Lợi ích này là **tình cờ**, không phải nhiễu tốt cho robot. Cách kiểm: chạy `navigate_replan(..., noise_std=0, inflate=0.35)` trên T1 và T3 (script riêng). Nếu giả thuyết đúng thì nhiễu 0 với biên 0,15 m cũng đạt 5/5.
- **Ranh giới với đường A*** (`phase --astar`, cùng `v_ref` 0,6 m/s, 5 seed tuning): như mục 3, ranh giới chuyển từ đường chéo `l_d ≈ W − 0,1 m` (bám tâm hành lang) thành đường thẳng đứng `l_d ≈ 0,2 m` không phụ thuộc `W`. Số lượt tới đích ở `l_d` 0,2 / 0,4 / 0,6 m là 29/30, 14/30, 1/30 (bám đường A*) so với 30/30, 30/30, 25/30 (bám tâm hành lang). CTE rms trung vị gần như không đổi (ví dụ `W` 1,2 m, `l_d` 0,4 m: 0,028 m với A* và 0,029 m với tâm). Vậy khác biệt nằm ở **khoảng hở của đường tham chiếu** (0,05 m so với `W/2 − 0,2`), không phải ở mức bám đường.
- **Trình bày:** `src/robot/figures/phase_heatmap.png` và `src/robot/figures/matrix.png`, vẽ bằng `src/robot/figures/plot.py` chỉ từ `results/phase.csv` và `results/matrix.csv`.

## Ghi nhận hỗ trợ

Dùng trợ lý AI (Claude Code) để hỗ trợ viết code TODO 1–7 và bonus, chạy thí nghiệm theo đúng thứ tự (dự đoán → chạy, mỗi thí nghiệm một lần), vẽ biểu đồ và soạn nháp báo cáo. Mình đã đọc lại và kiểm tra từng dòng code cùng các phép tính tay. Tài liệu: README, RUBRIC của nhánh Robot và READING.md (mục diffusion planner). Không trao đổi bài với bạn học.
