# Quy tắc chung Day 25 · K5 L3L4 · Track 4

Áp dụng cho cả hai nhánh. Mỗi nhánh có thêm quy tắc riêng trong `src/robot/RULES.md` hoặc `src/av/RULES.md`.

## Bài cá nhân

- Mỗi học viên nộp URL fork Public của mình trên LMS cho nhánh chính. Nếu làm cả hai nhánh, giữ nhánh phụ trong cùng fork theo [hướng dẫn nộp](SUBMISSION.md). Code TODO, kết quả và báo cáo là của bạn.
- Seed của bạn sinh từ MSSV (`--mssv`). Chạy bằng MSSV của người khác là nộp bài của người khác.
- Lấy số đo thực nghiệm từ file kết quả do code nộp sinh ra. Với phép tính tay, ghi công thức và tham số đã dùng. Không sửa tay file kết quả.
- Không sửa hay xoá test. Không sửa `verify.py` hay các file ghi "given" (`experiments.py`, `world.py`, `delay.py`, `scaffold.py`, gói `avsim/`). Không đổi lưới quét bắt buộc.

## Chọn và báo cáo

- Chọn tham số **chỉ** trên seed tuning. Seed eval chỉ dùng để báo số, không dùng để chọn hay chỉnh lại.
- Mỗi câu xếp hạng ghi rõ metric (CTE rms, jerk, thời gian, tỉ lệ thành công...) và điều kiện (tốc độ, mức trễ, độ rộng hành lang).
- Tách rõ điều bạn **đo được** với điều bạn **suy luận**. Kết quả là của mô phỏng, không suy ra cho xe hay robot thật.

## Dùng AI và trao đổi

Làm theo thông báo của Key Coach cho Day 25 về phạm vi dùng AI và mức trao đổi được phép. Ghi ngắn trong báo cáo bạn đã dùng AI vào việc gì. Bạn phải giải thích được mọi dòng code đã nộp. Nhánh AV có phần bảo vệ miệng 15 điểm.

## Hạn nộp

**23:59 ngày làm lab (11/12/2026), giờ Việt Nam (UTC+7)**, trừ khi Key Coach thông báo mốc khác. Nộp muộn theo quy định của lớp.

## Dữ liệu và bảo mật

- Lab này chỉ dùng dữ liệu mô phỏng, không cần và không được thêm dữ liệu thật vào repo.
- Không commit token, mật khẩu hay khoá API.
- `.gitignore` đã chặn `.venv/`, `.env`, cache và ảnh ngoài `docs/guide/`. Không xoá các dòng đó.
