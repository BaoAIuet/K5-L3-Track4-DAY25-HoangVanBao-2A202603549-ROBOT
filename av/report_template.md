# Báo cáo Day 25 · Lập kế hoạch và điều khiển · Nhánh AV

- Họ tên: <điền họ tên>
- MSSV: <điền MSSV>
- Repo: <điền link GitHub>

Mọi số trong báo cáo lấy từ `results.json` và `results/*.csv`. Mọi kết quả là mô phỏng trong AV-SIM. Khi so sánh hay xếp hạng, ghi rõ **metric** (CTE rms, `jerk_max_settled`, `completed`...) và **điều kiện** (tốc độ m/s, trễ s).

## 0. Dự đoán so với kết quả

| TN | Dự đoán (chép từ `results.json`) | Kết quả đo | Đúng / sai | Vì sao |
|---|---|---|---|---|
| C | <điền dự đoán C> | <điền số bãi đỗ thành công, độ cong lớn nhất> | <điền> | <điền> |
| A | <điền dự đoán A> | <điền luật nào hỏng trước (nếu có), ở tốc độ và trễ nào> | <điền> | <điền> |
| B | <điền dự đoán B> | <điền completed và CTE rms ở các mức trễ> | <điền> | <điền> |

## 1. Động học và đỗ xe (TN C)

- Bán kính quay tính tay ở `δ_max = 0,55 rad`, trục cơ sở 2,8 m: R = <điền phép tính và kết quả> m, tức độ cong <điền> 1/m.
- So với bán kính fillet 3 m của `plan_parking` và giới hạn độ cong 0,40 1/m của bãi đỗ: <điền nhận xét>.

| Seed | Hợp lệ | Độ cong lớn nhất (1/m) | Độ dài (m) | Tới đích |
|---|---|---|---|---|
| <điền> | <điền> | <điền> | <điền> | <điền> |

Nhận xét: <điền 2–3 câu, có số>.

## 2. Trễ actuator (TN A)

Bảng `completed` / CTE rms (m), đường trống, seed tuning đầu tiên.

| Luật | Tốc độ (m/s) | τ = 0 s | τ = 0,1 s | τ = 0,2 s | τ = 0,3 s |
|---|---|---|---|---|---|
| pure pursuit | 15 | <điền> | <điền> | <điền> | <điền> |
| pure pursuit | 23 | <điền> | <điền> | <điền> | <điền> |
| pure pursuit | 30 | <điền> | <điền> | <điền> | <điền> |
| Stanley | 15 | <điền> | <điền> | <điền> | <điền> |
| Stanley | 23 | <điền> | <điền> | <điền> | <điền> |
| Stanley | 30 | <điền> | <điền> | <điền> | <điền> |

- Luật hỏng trước (nếu có): <điền luật, tốc độ, mức trễ, metric>.
- Cơ chế. Quãng xe đi trong thời gian trễ `v·τ` = <điền phép tính ở ít nhất một tốc độ và mức trễ> m. Khoảng nhìn trước của pure pursuit `l_d = max(4, 0,5 v)` = <điền> m. Stanley đo sai số ở <điền>. Vì vậy <điền giải thích>.
- Độ êm: so bằng `jerk_max_settled`, không bằng `jerk_max`, vì <điền>.

## 3. Controller cao tốc (TN B)

- Tham số chọn trên seed tuning ở trễ 0,1 s: `k_lat` = <điền>, `k_soft` = <điền>. Lý do (theo `tune.csv`): <điền>.
- Seed eval ở trễ 0 (trung vị 4 seed):

| Metric | Đo được | Ngưỡng | Đạt |
|---|---|---|---|
| Hoàn thành | <điền>/4 | 4/4 | <điền> |
| CTE rms (m) | <điền> | ≤ 0,30 | <điền> |
| `jerk_max_settled` (m/s³) | <điền> | ≤ 8 | <điền> |
| Gia tốc ngang lớn nhất (m/s²) | <điền> | ≤ 3,0 | <điền> |
| Thời gian hoàn thành (s) | <điền> | | |

- Ở trễ 0,1 / 0,2 / 0,3 s: <điền completed, tiến độ, CTE rms>. Vì sao: <điền, dùng cơ chế ở mục 2>.

## 4. Giới hạn

1. <điền giới hạn 1, cụ thể, có số nếu được>
2. <điền giới hạn 2>
3. <điền giới hạn 3>

Thảo luận diffusion planner: <điền 2–4 câu: planner học từ dữ liệu vẫn cần controller bám quỹ đạo, vậy kết quả TN A có thay đổi không?>

## 5. Bonus (xoá mục này nếu không làm)

- MPC, có và không bù trễ, so với pure pursuit và Stanley ở cùng tốc độ và mức trễ: <điền>.
- Safety filter: <điền completed, `jerk_max_settled` và CTE rms có và không có filter, ở cùng mức trễ>.
- Mức thử thách: <điền mức, mã eval, v_set, thời gian, jerk>.

## Ghi nhận hỗ trợ

<điền: công cụ AI, bạn học, tài liệu đã dùng, và dùng cho phần nào. Ghi "Không" nếu không dùng.>
