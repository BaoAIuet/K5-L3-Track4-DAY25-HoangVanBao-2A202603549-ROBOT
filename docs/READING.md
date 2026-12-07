# Đọc thêm (10 phút, không code, không chấm riêng)

Hai chủ đề dưới đây **không có TODO**. Chúng dùng cho phần thảo luận 10 phút lúc 2:15 và cho câu hỏi "giới hạn" trong báo cáo. Bạn chỉ cần đọc phần tóm tắt hoặc abstract, không cần đọc hết bài.

## 1. Diffusion planner: học cả quỹ đạo thay vì viết luật

Planner trong lab (A*, RRT*, đổi làn bậc 5) đều do người viết: có hàm chi phí, có ràng buộc, có thể chứng minh tính chất. Diffusion planner học một **phân bố quỹ đạo** từ dữ liệu lái, rồi sinh quỹ đạo mới bằng cách khử nhiễu dần từ nhiễu ngẫu nhiên. Có thể thêm "hướng dẫn" (guidance) lúc sinh, ví dụ phạt va chạm hay thưởng tiến độ.

| Bài | Ý chính |
|---|---|
| Janner và cộng sự, *Planning with Diffusion for Flexible Behavior Synthesis*, ICML 2022 (Diffuser) | Sinh cả quỹ đạo trạng thái và hành động cùng lúc; guidance bằng gradient của phần thưởng |
| Chi và cộng sự, *Diffusion Policy: Visuomotor Policy Learning via Action Diffusion*, RSS 2023 | Sinh chuỗi hành động cho tay máy từ ảnh; xử lý tốt hành vi nhiều mode |
| Yang và cộng sự, *Diffusion-ES: Gradient-free Planning with Diffusion for Autonomous Driving and Zero-Shot Instruction Following*, CVPR 2024 | Dùng mô hình diffusion làm bộ đề xuất quỹ đạo, chọn bằng hàm thưởng không cần đạo hàm |
| Zheng và cộng sự, *Diffusion-Based Planning for Autonomous Driving with Flexible Guidance*, ICLR 2025 | Diffusion planner cho xe, kết hợp dự đoán xe khác và lập kế hoạch cho xe mình |

**Câu hỏi thảo luận** (trả lời ngắn trong báo cáo, mục "Giới hạn"):

1. Quỹ đạo do diffusion sinh ra vẫn phải được một controller bám theo. Kết quả thí nghiệm trễ actuator của bạn có thay đổi không nếu planner là diffusion? Vì sao?
2. Planner viết tay có thể kiểm tra trực tiếp (độ cong ≤ 0,40, không va chạm). Bạn sẽ kiểm tra quỹ đạo do diffusion sinh ra bằng gì trước khi gửi cho xe?

## 2. Safety filter và CBF-QP

Bonus safety filter của nhánh AV là bản **đơn giản**: kẹp gia tốc ngang và phanh khi thời gian tới va chạm (TTC) quá nhỏ. Cách làm chặt chẽ hơn trong tài liệu là **control barrier function** (CBF): định nghĩa một hàm h(x) ≥ 0 trên vùng an toàn, rồi ở mỗi bước giải một bài toán quy hoạch bậc hai (QP) tìm lệnh gần lệnh của controller nhất mà vẫn giữ h không giảm quá nhanh.

| Bài | Ý chính |
|---|---|
| Ames và cộng sự, *Control Barrier Function Based Quadratic Programs for Safety Critical Systems*, IEEE TAC 2017 | Công thức CBF-QP, ví dụ giữ khoảng cách với xe trước (adaptive cruise control) |
| Ames và cộng sự, *Control Barrier Functions: Theory and Applications*, ECC 2019 | Bài tổng quan ngắn, dễ đọc hơn |

**Câu hỏi thảo luận:**

1. Filter trong lab không biết trễ actuator. Một CBF thiết kế cho hệ không trễ có còn đảm bảo an toàn khi lệnh tới chậm 0,2 s không?
2. Filter đổi an toàn lấy gì? Dùng số `jerk_max_settled` và `cte_rms` có và không có filter của bạn để trả lời.

## Tài liệu gốc cho các thuật toán trong lab

- Coulter, *Implementation of the Pure Pursuit Path Tracking Algorithm*, CMU-RI-TR-92-01, 1992.
- Thrun và cộng sự, *Stanley: The Robot that Won the DARPA Grand Challenge*, Journal of Field Robotics, 2006.
- Snider, *Automatic Steering Methods for Autonomous Automobile Path Tracking*, CMU-RI-TR-09-08, 2009. So sánh pure pursuit, Stanley và các luật khác ở nhiều tốc độ.
- Werling và cộng sự, *Optimal Trajectory Generation for Dynamic Street Scenarios in a Frenét Frame*, ICRA 2010. Đa thức bậc 5 cho đổi làn.
- Karaman và Frazzoli, *Sampling-based Algorithms for Optimal Motion Planning*, IJRR 2011. RRT*.
- Hart, Nilsson và Raphael, *A Formal Basis for the Heuristic Determination of Minimum Cost Paths*, IEEE Transactions on Systems Science and Cybernetics, 1968. A*.
- Elfes, *Using Occupancy Grids for Mobile Robot Perception and Navigation*, IEEE Computer, 1989. Lưới chiếm chỗ.
- Lynch và Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, 2017. Chương 4 và 6 (động học thuận, ngược), chương 10 (lập kế hoạch chuyển động).
