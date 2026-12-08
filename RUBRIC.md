# Rubric Day 25 · K5 L3L4 · Track 4

Coach chấm nhánh chính theo rubric tương ứng.

| Nhánh | Điểm bắt buộc | Rubric chi tiết |
|---|---|---|
| AV | Hiệu quả 35 · Dự đoán 20 · Chẩn đoán 20 · Bảo vệ miệng 15 · Tái lập 10 | [Rubric AV](src/av/RUBRIC.md) |
| Robot | TODO 30 · Thí nghiệm 15 · Tái lập và quy trình 15 · Báo cáo 40 | [Rubric Robot](src/robot/RUBRIC.md) |

Rubric của mỗi nhánh có 100 điểm bắt buộc, tối đa 10 điểm bonus trong nhánh và tổng điểm nhánh tối đa 100. Mỗi rubric quy định bằng chứng chấm và điều kiện áp dụng trần 60 điểm.

## Điểm cộng khi hoàn thành cả hai nhánh

Coach chấm nhánh chính theo rubric của nhánh đó, tối đa 100 điểm kể cả bonus trong nhánh. Nhánh còn lại (nhánh phụ) cho tối đa **10 điểm cộng**.

**Điểm cuối = min(100, điểm nhánh chính + điểm cộng).**

Chỉ xét điểm cộng khi bộ kiểm của nhánh chính không còn `FAIL`. Nhánh phụ phải nằm trong cùng fork, dùng cùng MSSV và cùng tệp báo cáo. Không tạo fork thứ hai.

| Mục | Điểm | Đạt khi | Bằng chứng |
|---|---:|---|---|
| Nhánh phụ chạy đúng | 5 | `python verify.py --rerun` trong `src/<nhánh phụ>/` không còn `FAIL`. Cho phép `WARN`. Có một `FAIL` bất kỳ thì mục này được 0. | đầu ra `verify.py` của nhánh phụ |
| Báo cáo nhánh phụ | 3 | Mục `# Nhánh phụ` ở cuối báo cáo điền đủ các phần của mẫu nhánh phụ. Số trích khớp tệp kết quả của nhánh đó. | báo cáo, kết quả nhánh phụ |
| So sánh hai nhánh | 2 | Một đoạn ngắn so sánh cách sai số bám đường (CTE) thay đổi theo điều kiện chạy (trễ ở AV, khoảng nhìn trước và bề rộng hành lang ở Robot). Trích ít nhất một số từ mỗi nhánh và ghi điều kiện so sánh. | báo cáo |

- Không tính bonus trong nhánh phụ (ví dụ `tier` ở AV và mục Bonus trong mẫu báo cáo).
- [Quy tắc chung](RULES.md) áp dụng cho cả nhánh phụ. Vi phạm ở nhánh nào cũng áp trần 60 cho toàn bài và không cộng điểm cộng.
- Coach có thể hỏi về code nhánh phụ. Học viên không giải thích được thì mục "Nhánh phụ chạy đúng" được 0.
