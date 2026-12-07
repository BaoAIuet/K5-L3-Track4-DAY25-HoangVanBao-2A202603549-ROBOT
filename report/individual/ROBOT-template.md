# Báo cáo Day 25 · Lập kế hoạch và điều khiển · Nhánh Robot

- Họ tên: <điền họ tên>
- MSSV: <điền MSSV>
- Repo: <điền link GitHub>

Lấy số đo từ `results.json` và `results/*.csv`. Với phép tính tay, ghi công thức và tham số đã dùng. Mọi kết quả là mô phỏng numpy 2D của lab. Khi so sánh hay xếp hạng, ghi rõ **metric** (tỉ lệ tới đích, thời gian TB, CTE rms, khoảng hở nhỏ nhất...) và **điều kiện** (`v_ref` m/s, `l_d` m, bề rộng hành lang m).

## 0. Dự đoán so với kết quả

| TN | Dự đoán (chép từ `results.json`) | Kết quả đo | Đúng / sai | Vì sao |
|---|---|---|---|---|
| A | <điền dự đoán A> | <điền cặp planner × `l_d` thắng, cặp nào va chạm> | <điền> | <điền> |
| B | <điền dự đoán B> | <điền hình dạng ranh giới theo `W × l_d`> | <điền> | <điền> |

## 1. Tay máy và lưới chiếm chỗ

- `arm`: <điền số điểm với tới được>/200 điểm với tới được, sai số FK lớn nhất <điền> m. Số điểm kỳ vọng theo vành khuyên `|l1 − l2| ≤ r ≤ l1 + l2`: <điền>.
- Điểm `(0,5; 0,2)`: <điền số nghiệm IK và hai cặp `(q1, q2)`>.
- Một vật cản điểm sau khi làm phồng 0,25 m trên lưới 0,05 m chiếm <điền phép tính và số ô> ô.

## 2. Planner × controller (TN A)

Ghi ít nhất hai chỉ số eval trong số thời gian tới đích trung bình, CTE rms trung vị và khoảng hở nhỏ nhất từ `matrix.summary_eval`. Chép số gốc hoặc làm tròn đến 2 hay 3 chữ số thập phân. Nếu có ít hơn hai chỉ số, ghi tất cả số đo hiện có và số lượt tới đích dạng `X/5`. Điền “không có số đo” cùng lý do ở các mục không đo được, chẳng hạn `0/5` lượt tới đích vì cả 5 lượt đều `no_path`.

Seed tuning, `v_ref` = 0,6 m/s. Mỗi ô: tới đích / va chạm (trên 5), thời gian TB của lượt tới đích (s).

| Planner | `l_d` = 0,3 m | `l_d` = 0,6 m | `l_d` = 1,0 m | Lập kế hoạch (ms, trung vị) | Độ cong lớn nhất (1/m, trung vị) |
|---|---|---|---|---|---|
| A* | <điền> | <điền> | <điền> | <điền> | <điền> |
| A* + làm mượt | <điền> | <điền> | <điền> | <điền> | <điền> |
| RRT* | <điền> | <điền> | <điền> | <điền> | <điền> |
| RRT* + làm mượt | <điền> | <điền> | <điền> | <điền> | <điền> |

- Cặp được chọn trên seed tuning: <điền planner, `l_d`>. Trên 5 seed eval: tới đích <điền>/5, thời gian TB <điền> s, CTE rms trung vị <điền> m, khoảng hở nhỏ nhất <điền> m.
- Thời gian lập kế hoạch: <điền so A* và RRT*, có số `n_expanded` / `n_nodes`>.
- Cơ chế của các lượt va chạm: <điền, dựa trên số đo (ví dụ khoảng hở nhỏ nhất, độ cong), có ít nhất một phép tính>.

## 3. Câu hỏi mở: khoảng nhìn trước × bề rộng hành lang (TN B)

Seed tuning, đường tham chiếu = tâm hành lang, `v_ref` = 0,6 m/s. Mỗi ô: số lượt tới đích trên 5.

| `W` (m) \ `l_d` (m) | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 | 1,2 | 1,4 | `l_d` chọn | Eval |
|---|---|---|---|---|---|---|---|---|---|
| 0,6 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |
| 0,8 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |
| 1,0 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |
| 1,2 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |
| 1,4 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |
| 1,6 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền>/5 |

- Quan hệ gần đúng của ranh giới: <điền, ví dụ dạng `l_d ≲ f(W)`, dẫn ô cụ thể trong bảng>.
- Giải thích hình học: <điền: pure pursuit nhắm tới điểm cách `l_d`, ở góc hành lang đường thẳng tới điểm đó đi cách tường bao xa? Có ít nhất một phép tính với bán kính robot 0,2 m>.
- Khi nào quan hệ này có thể sai, và kiểm thế nào: <điền một trường hợp và một thí nghiệm thêm>.
- `l_d` chọn tăng hay giảm theo `W`, vì sao quy tắc `choose` (tới đích trước, rồi nhanh) cho kết quả đó: <điền>.

## 4. Giới hạn

1. <điền giới hạn 1, cụ thể, có số nếu được>
2. <điền giới hạn 2>
3. <điền giới hạn 3>

Thảo luận diffusion planner: <điền 2–4 câu: planner học từ dữ liệu vẫn đưa đường cho controller bám, vậy kết quả TN A và TN B có thay đổi không?>

## 5. Bonus

Chỉ giữ và điền các dòng bonus bạn đã làm. Xóa cả mục này nếu bỏ qua bonus.

- Bản đồ tự dựng + lập lại kế hoạch: <điền tỉ lệ tới đích ở nhiễu 0 / 0,02 / 0,05 / 0,1 m, so với TN A ở cùng `l_d` 0,6 m và `v_ref` 0,6 m/s>.
- Phân tích một lượt hỏng: <điền seed, mức nhiễu, `status`, khoảng hở nhỏ nhất, `n_replans`, và giả thuyết nguyên nhân>.
- Ranh giới với đường A*: <điền so với mục 3 ở cùng `v_ref`>.

## Ghi nhận hỗ trợ

<điền: công cụ AI, bạn học, tài liệu đã dùng, và dùng cho phần nào. Ghi "Không" nếu không dùng.>
