"""Sinh toàn bộ trang HTML tĩnh của Pitech Lab.
Chạy:  python3 tools/build.py   (từ thư mục gốc của repo)
Sửa nội dung trong tools/*.py rồi chạy lại; không sửa tay các tệp .html được sinh ra."""
import os
import re
import unicodedata
import sys
from html import escape as e

sys.path.insert(0, os.path.dirname(__file__))
from layout import (page, redirect, page_hero, section, head, chips, rows, steps, cards, cta, facts,
                    LAB_MAIL, LAB_PHONE, LAB_PHONE_TEL, LAB_ADDR, ICON)
from courses import COURSES, TRACK, GROUPS, SUBGROUPS
from layout import ICON_NHOM
from team_data import PEOPLE

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
UPRIGHT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = {}


def out(name, html):
    OUT[name] = html


PEOPLE[0]['photo'] = 'assets/img/team-ngo-hoang-huy.webp'

# ---------------------------------------------------------------- Dữ liệu dùng chung
DIRECTIONS = [
    dict(id='huong-1', label='Hướng 1', name='Trí tuệ nhân tạo và Khoa học dữ liệu', short='Tìm ảnh tương tự, gợi ý cho nhóm và dự báo từ dữ liệu.',
         intro='Nghiên cứu, phát triển các phương pháp và mô hình trí tuệ nhân tạo, học máy, học sâu, thị giác máy tính, hệ thống gợi ý và phân tích, dự báo dữ liệu.',
         focus='Tập trung ứng dụng trong y tế, công nghiệp, nông nghiệp, kinh tế, kinh doanh và tài chính.',
         topics=[
             ('Tìm kiếm ảnh theo nội dung (CBIR)', 'Chuẩn hóa đặc trưng, học độ đo khoảng cách, thuật toán xếp hạng đa tạp EMR và hợp nhất xếp hạng cho truy vấn nhiều ảnh; ứng dụng truy vấn ảnh y tế và hỗ trợ chẩn đoán bệnh da. Nhận dạng nhãn mở: bổ sung loại mới mà không phải huấn luyện lại.'),
             ('Hệ gợi ý cho nhóm (GRS)', 'Đo mức đồng thuận trong nhóm, lọc cộng tác kết hợp tích phân mờ Choquet và bỏ phiếu Borda, tập neutrosophic; làm việc trên dữ liệu đánh giá thưa.'),
             ('Học biểu diễn JEPA', 'Học biểu diễn theo kiến trúc dự đoán nhúng chung, dùng chung cho tìm kiếm ảnh, hệ gợi ý và dự báo chuỗi thời gian.'),
             ('Hệ hỗ trợ ra quyết định', 'Dùng đại số gia tử để mô hình hóa đánh giá bằng ngôn ngữ, hỗ trợ phân loại và cảnh báo trong kinh tế, tài chính.'),
         ],
         tags=['Học máy', 'Học sâu', 'Thị giác máy tính', 'Hệ thống gợi ý', 'Phân tích và dự báo dữ liệu']),
    dict(id='huong-2', label='Hướng 2', name='An toàn thông tin và tính toán tin cậy', short='Mật mã từ lý thuyết số, bảo mật Blockchain và an toàn cho hệ đa tác tử.',
         intro='Nghiên cứu các phương pháp, thuật toán và giải pháp bảo đảm an toàn, bảo mật và tính tin cậy của dữ liệu và hệ thống.',
         focus='Tập trung vào mật mã dựa trên lý thuyết số và bài toán Diophantine, bảo mật dữ liệu và giao dịch Blockchain, an toàn và bảo mật trong các hệ thống đa tác tử (Multi-Agent Systems).',
         topics=[
             ('Mật mã và bài toán Diophantine', 'Khai thác kết quả của lý thuyết số và bài toán Diophantine để xây dựng lược đồ bảo mật cho dữ liệu và giao dịch Blockchain.'),
             ('An toàn cho hệ đa tác tử', 'Agent kế thừa đúng quyền của người dùng (RBAC/ABAC), chỉ đọc dữ liệu nghiệp vụ, chạy mã trong vùng xử lý biệt lập, che dữ liệu cá nhân và ghi vết mọi bước.'),
             ('Kiểm chứng hình thức', 'Dùng hệ chứng minh Lean cùng tác tử AI để mỗi bước suy luận đều được máy kiểm tra.'),
             ('Kỹ nghệ phần mềm an toàn', 'DevSecOps cho triển khai trên đám mây; bảo mật ứng dụng di động.'),
         ],
         tags=['Mật mã', 'Lý thuyết số', 'Bài toán Diophantine', 'Blockchain', 'Hệ thống đa tác tử']),
    dict(id='huong-3', label='Hướng 3', name='AIoT và các hệ thống thông minh', short='Kết hợp AI với camera và cảm biến để phân tích chuyển động, xử lý ngay trên thiết bị.',
         intro='Nghiên cứu, thiết kế và phát triển các hệ thống tích hợp Trí tuệ nhân tạo và Internet vạn vật (AIoT), Edge AI và các hệ thống thông minh, tự hành.',
         focus='Tập trung ứng dụng trong công nghiệp, nông nghiệp và tự động hóa.',
         topics=[
             ('AI cho giáo dục thể chất', 'Kết hợp camera, cảm biến quán tính IMU và cảm biến nhịp tim với chuỗi nhiều agent để phân tích tư thế vận động theo thời gian thực. Kết quả đưa vào sản phẩm PoseAI.'),
             ('Edge AI và hệ tự hành', 'Đưa mô hình AI xuống thiết bị biên để xử lý tại chỗ, giảm độ trễ và không phải gửi dữ liệu ra ngoài.'),
             ('Cảm biến và đo lường thông minh', 'Dữ liệu cảm biến cho giám sát, kiểm tra chất lượng và bảo trì dự đoán; mạng cảm biến không dây cho nông nghiệp.'),
         ],
         tags=['AIoT', 'Edge AI', 'Cảm biến IMU', 'Hệ thống tự hành', 'Tự động hóa']),
]

ACTIVITIES = [
    ('2026', 'cong-bo', 'Công bố', 'Multi-view Image Dissimilarity Based on TOPSIS and Jaccard', 'Đang phản biện tại 9th International Conference on Smart Computing and Informatics (SCI-2027), 26–27/4/2027 tại Hà Nội, kỷ yếu Springer LNNS. Độ đo NA-TOPSIS ghép nhiều đặc trưng ảnh đông cứng với độ chồng lấp lân cận Jaccard trong TOPSIS; thử nghiệm năm phần trên DermNet, ROCOv2 và SCIN. Nguyễn Thanh Ý, Hoàng Xuân Trung, Ngô Nguyên Khôi, Phạm Thị Ngọc, Nguyễn Ngọc Khải, Nguyễn Văn Quyền, Ngô Hoàng Huy, Trần Trung.', 'https://sciconf.co/', 'Trang hội thảo SCI-2027'),
    ('2026', 'cong-bo', 'Công bố', 'Intuitionistic Fuzzy Preference Representations for Interest-Based Community Discovery under Sparse Explicit Feedback', 'Đang phản biện tại 9th International Conference on Smart Computing and Informatics (SCI-2027), 26–27/4/2027 tại Hà Nội, kỷ yếu Springer LNNS. Biểu diễn sở thích bằng số mờ trực cảm Gauss để tìm cộng đồng người dùng cùng sở thích khi dữ liệu đánh giá thưa; thử nghiệm thí điểm trên MovieLens 100K và FilmTrust. Phạm Thị Ngọc, Ngô Nguyên Khôi, Ngô Mai Bảo Khánh, Ngô Hoàng Sơn, Lưu Thị Bích Hường, Trần Văn Huy, Ngô Hoàng Huy, Trần Trung.', 'https://sciconf.co/', 'Trang hội thảo SCI-2027'),
    ('2026', 'cong-bo', 'Công bố', 'Towards Open-Set Dermatology Image Recognition: Training-Free Manifold Ranking and Class Re-Ranking on Frozen DINOv2 Features', 'Hội nghị quốc tế CSA 2026 (18th International Conference on Computer Science and its Applications), Kitakyushu, Nhật Bản, 27–29/12/2026; có trong chương trình hội nghị. Nguyễn Thanh Ý, Ngô Hoàng Huy, Trần Trung, Ngô Nguyên Khôi, Phạm Thị Ngọc, Lưu Thị Bích Hường, Ngô Hoàng Sơn.', 'http://csa-conference.org/2026/CSA_2026_Programbook_v0.5.pdf', 'Chương trình hội nghị'),
    ('2026', 'cong-bo', 'Công bố', 'Evaluating Open-Weight Language Models on Vietnamese High School Knowledge: Effects of Scale, Specialization, and Prompting', 'Đã báo cáo tại ICDSAIA 2026 (2nd International Conference on Data Science, AI and Applications), Hà Nội, 09–10/12/2026, do Trường Đại học Công nghệ Đông Á và University of Salford tổ chức. Vũ Hải Đăng, Ngô Hoàng Huy, Trần Trung, Lưu Thị Bích Hường, Phạm Thị Ngọc.'),
    ('2026', 'cong-bo', 'Công bố', 'Reliability-Oriented Vietnamese Legal Contradiction Detection via Controlled Data Generation and Cached Embedding Fusion', 'Đã báo cáo tại ICMEET-2026 đồng tổ chức với IC3T-2026 (Springer), Telkom University, Bali, Indonesia, 13–15/10/2026; bài số 33, có giấy chứng nhận báo cáo. Nguyễn Đức Hoàng Phúc, Lưu Văn Sơn, Trang Ha, Phạm Thị Ngọc, Ngô Nguyên Khôi, Nguyễn Văn Quyền.'),
    ('2026', 'cong-bo', 'Công bố', 'Consensus-Driven Group Recommendation on Sparse Explicit Feedback: A Collaborative Filtering and Choquet–Borda Aggregation Framework', 'Bản thảo arXiv:2603.21012 [cs.IR]; bản sửa vòng 3 có tên Consensus-Driven Group Recommendation with Borda-Enhanced Candidate Selection Using Geometry-Evidence-Aware Similarity and Fuzzy Choquet Integral under Sparse Explicit Feedback. Khung GEASF gợi ý cho nhóm khi dữ liệu chỉ có (người dùng, sản phẩm, điểm đánh giá) rất thưa: độ đo tương đồng GEAS kết hợp thành phần hình học với thành phần bằng chứng, tập ứng viên bổ sung bằng Borda Count, tổng hợp ý kiến bằng tích phân Choquet; thử nghiệm trên MovieLens100K và FilmTrust, so sánh với NeuMF. Nguyễn Vân Anh, Ngô Hoàng Huy, Ngô Nguyên Khôi, Phạm Thị Ngọc, Ngô Mai Bảo Khánh, Nguyễn Văn Quyền, Trần Trung.'),
    ('2026', 'cong-bo', 'Công bố', 'Jaccard-Integrated Collaborative Filtering for Group Recommender Systems Based on the Choquet Fuzzy Integral', 'Hội thảo quốc gia VNICT 2026, Trường Đại học Hà Nội. Phạm Thị Ngọc và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'Efficient Open-Vocabulary Visual Relationship Detection via Semantic Filtering and Greedy Matching', 'Discover Artificial Intelligence (Scopus Q1). Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'Applying DevSecOps for Secure Software Deployment in Cloud Computing Environments', 'Hội nghị SCI-2026, giải Best Paper Award. Phạm Thị Ngọc, Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'A RabbitMQ-Driven Microservice Architecture Integrated with Generative AI for Educational Question Bank Management', 'Hội nghị ICMEET-2026, giải Best Paper Award. Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'U-Norm: A Geometry-Preserving Framework for Global Affine Vector Normalization with Applications to Image Retrieval', 'Bản thảo trên ResearchGate. Nguyễn Thanh Ý, Ngô Nguyên Khôi, Phạm Thị Ngọc, Ngô Hoàng Huy, Ngô Mai Bảo Khánh.'),
    ('2026', 'cong-bo', 'Công bố', 'Hedge-algebra linguistic risk triage with budgeted information refinement for financial decision support', 'Bản thảo (preprint) trên ResearchGate, 12/2026, chưa qua bình duyệt; phiên bản v7.0 có tên Multi-hedge linguistic decision support for financial risk triage with budgeted information refinement and minimax certification. HA-BIR dùng một đại số gia tử xuyên suốt từ báo cáo tài chính đến hành động: học luật ngôn ngữ từ dữ liệu có rất ít sự kiện kiệt quệ, diễn đạt rủi ro bằng một từ, rồi chọn hành động kèm cận trên của tổn thất do quyết định bằng từ. Thử nghiệm trên dữ liệu sáu nền kinh tế. Ngô Hoàng Huy, Ngô Mai Bảo Khánh, Đặng Quốc Hữu, Phạm Thị Ngọc, Ngô Nguyên Khôi, Nguyễn Công Tuấn, Trần Thị Nhung.', 'https://www.researchgate.net/publication/419451118_Hedge-algebra_linguistic_risk_triage_with_budgeted_information_refinement_for_financial_decision_support', 'Xem trên ResearchGate'),
    ('2026', 'cong-bo', 'Công bố', 'Certified Top-K Search for Weighted Sums of Mahalanobis Distances with One Inner-Product Index', 'Bản thảo (preprint) trên ResearchGate, 12/2026, chưa qua bình duyệt; phiên bản v13 có tên Exact Top-K Multi-View Retrieval on Unmodified Vector-Search Infrastructure via Adaptive Mahalanobis Quadratic Bounds. Phương pháp AMQB tìm đúng K ảnh gần nhất cho điểm hợp nhất nhiều đặc trưng (tổng có trọng số của các khoảng cách Mahalanobis) chỉ bằng một chỉ mục tích trong có sẵn như FAISS, Milvus, có chứng minh kết quả trùng với quét toàn bộ; thử nghiệm trên sáu bộ dữ liệu mô phỏng và bộ ảnh da liễu DermNet. Ngô Nguyên Khôi, Ngô Hoàng Huy, Phạm Thị Ngọc, Nguyễn Thanh Ý.', 'https://www.researchgate.net/publication/419336930_Certified_Top-K_Search_for_Weighted_Sums_of_Mahalanobis_Distances_with_One_Inner-Product_Index', 'Xem trên ResearchGate'),
    ('2026', 'cong-bo', 'Công bố', 'Learning Linear Fusion Weights for Pretrained CNN/Transformer Features in Content-Based Image Retrieval', 'Bản thảo (preprint) trên ResearchGate, đăng 10/2026; bản sửa 2.2 ngày 19/12/2026, chưa qua bình duyệt. Phương pháp GAL–OMR học khoảng cách cho truy vấn ảnh theo nội dung trên các đặc trưng CNN/Transformer đã huấn luyện sẵn mà không phải huấn luyện lại mạng: học hình học trong từng đặc trưng (GAL) rồi hợp nhất các đặc trưng bằng trọng số tuyến tính (OMR), chỉ cần thông tin liên quan tương đối thay vì nhãn lớp; điểm hợp nhất vẫn tìm được đúng thứ tự trên một chỉ mục vector. Thử nghiệm trên ba bộ ảnh y tế DermNet, ROCOv2, SCIN. Nguyễn Thanh Ý, Ngô Hoàng Huy, Ngô Nguyên Khôi, Phạm Thị Ngọc, Nguyễn Hải Vân, Nguyễn Văn Quyền, Trần Trung.', 'https://www.researchgate.net/publication/415287896_Learning_Linear_Fusion_Weights_for_Pretrained_CNNTransformer_Features_in_Content-Based_Image_Retrieval', 'Xem trên ResearchGate'),
    ('2025', 'cong-bo', 'Công bố', 'A Novel Fusion Ranking Multi-Query Method for Image Retrieval and its Application in Skin Disease Diagnosis', 'Nonlinear Phenomena in Complex Systems 28(4), 367–376 (Scopus). Trần Văn Huy, Đào Văn Tuyết, Ngô Nguyên Khôi, S. Ablameyko, Ngô Hoàng Huy, Nguyễn Văn Đoàn.'),
    ('2025', 'cong-bo', 'Công bố', 'Investigating Security Challenges and Implementing Secure Features in Mobile App Development with React Native and Kotlin', 'IEEE EEE-AM 2025 (Scopus). Phạm Thị Ngọc và cộng sự.'),
    ('2025', 'de-tai', 'Đề tài', 'Ứng dụng AI và Big Data trong đánh giá thể chất sinh viên các trường đại học sư phạm', 'Quỹ Phát triển khoa học và công nghệ Quốc gia (NAFOSTED), mã NCUD.10-2025.08, từ 2025. Các thành viên Lab tham gia nghiên cứu; sản phẩm PoseAI phát triển từ đề tài này.'),
    ('2024–2025', 'de-tai', 'Đề tài', 'Nghiên cứu, ứng dụng công nghệ Big Data xây dựng hệ thống quản lý dữ liệu', 'Đề tài cấp Bộ, 12/2024 – 12/2025. Các thành viên Lab tham gia nghiên cứu.'),
    ('2024–2025', 'dao-tao', 'Đào tạo', 'Hai nghiên cứu sinh bảo vệ thành công luận án tiến sĩ', 'Do TS. Ngô Hoàng Huy hướng dẫn chính, tại Trường Đại học Điện lực, về truy vấn ảnh theo nội dung và xếp hạng đa tạp.'),
    ('2024', 'cong-bo', 'Công bố', 'Nonlinear Fusion of Multiple Efficient Manifold Rankings in Content-Based Medical Image Retrieval', 'International Symposium on Grids & Clouds (ISGC 2024), Đài Bắc. Proceedings of Science 458.'),
    ('2024', 'cong-bo', 'Công bố', 'Combining EMR Rankings for Multi-Image Queries', 'International Computer Symposium (ICS 2024), Đài Loan.'),
    ('2024', 'cong-bo', 'Công bố', 'Ba báo cáo tại Hội nghị FAIR 2024', 'Học chuẩn hóa đặc trưng ảnh bằng cực đại chuẩn Frobenius; xác định đường F0 của đoạn hữu thanh trong câu tiếng Việt; nhận dạng sản phẩm bằng học sâu kết hợp tri thức ngữ nghĩa.'),
    ('2025', 'cong-bo', 'Công bố', 'Flexible Vietnamese Typing with Dual Keystrokes', 'Hội nghị quốc gia FAIR 2025, Trường Đại học Công nghiệp Hà Nội, 21–22/8/2025. Lê Phước Lộc, Đào Văn Tuyết, Nguyễn Hữu Thế, Ngô Hoàng Huy, Nguyễn Văn Quyền và cộng sự.'),
    ('2023', 'cong-bo', 'Công bố', 'Efficient Content-based Image Retrieval Based on Anchor Point Selection in Manifold Ranking with Combined CNN and Low-Level Features', 'Nonlinear Phenomena in Complex Systems (Scopus), 2023.'),
    ('2021', 'cong-bo', 'Công bố', 'E-Health System Based on Telemedicine Platform and GRID Layer Model', 'Nonlinear Phenomena in Complex Systems (Scopus), 2021.'),
    ('2020', 'cong-bo', 'Công bố', 'Enhancing the Performance of Manifold Ranking in Image Retrieval using Combined Rank on Low-level Features and Embedded Vectors', 'Journal of Information Hiding and Multimedia Signal Processing (Scopus), 2020.'),
    ('2020', 'cong-bo', 'Công bố', 'A Modified Efficient Manifold Ranking Algorithm for Large Database Image Retrieval', 'Nonlinear Phenomena in Complex Systems (Scopus), 2020.'),
    ('2020', 'cong-bo', 'Công bố', 'A New Computational Method for Determining Parameters Representing Fundamental Frequency Contours of Speech Words', 'Journal of Information Hiding and Multimedia Signal Processing (Scopus), 2020.'),
    ('2020', 'cong-bo', 'Công bố', 'Về một hệ luật ngôn ngữ xây dựng toán tử Hint và áp dụng trong nâng cao độ tương phản ảnh mầu', 'Tạp chí Khoa học, Trường Đại học Hải Phòng, số 1, 01/2020, tr. 49–58. Nguyễn Văn Quyền. Mở rộng hệ 5 luật của toán tử Hint trong bài Applied Soft Computing 2019 thành hệ 7 luật với hai gia tử very và little.'),
    ('2020', 'cong-bo', 'Công bố', 'Về một hệ luật ngôn ngữ xây dựng toán tử Hint và áp dụng trong nâng cao độ tương phản ảnh mầu (bản có thực nghiệm)', 'Tạp chí Nghiên cứu Khoa học và Công nghệ Quân sự, số 68, 08/2020, tr. 160–170 (ISSN 1859-1043). Nguyễn Văn Quyền, Ngô Hoàng Huy, Nguyễn Văn Đoàn, Phạm Thị Kim Dung. Bản mở rộng của bài cùng tên trên Tạp chí Khoa học ĐH Hải Phòng: thêm thuật toán áp dụng toán tử Hint và thực nghiệm trên TID2013.'),
    ('2019', 'cong-bo', 'Công bố', 'Multichannel Image Contrast Enhancement Based on Linguistic Rule-Based Intensificators', 'Applied Soft Computing 76 (2019) 744–762, Elsevier (SCIE, Q1). Ngô Hoàng Huy, Nguyễn Cát Hồ, Nguyễn Văn Quyền. Đề tài NAFOSTED 102.01-2017.06.', 'https://doi.org/10.1016/j.asoc.2018.12.034', 'DOI 10.1016/j.asoc.2018.12.034'),
    ('2019', 'cong-bo', 'Công bố', 'A Novel Non-Gaussian Feature Normalization Method and its Application in Content Based Image Retrieval', 'Nonlinear Phenomena in Complex Systems (Scopus), 2019.'),
    ('2019', 'cong-bo', 'Công bố', 'Enhancing Remote Sensing Image Contrast based on Combination of Fuzzy Logic and Local Approach', 'Journal of Information Hiding and Multimedia Signal Processing (Scopus), 2019.'),
    ('2019', 'cong-bo', 'Công bố', 'Tonal Languages Speech Synthesis Using an Indirect Pitch Markers and the Quantitative Target Approximation Methods', 'Journal of the Belarusian State University. Mathematics and Informatics (Scopus), 2019.'),
    ('2017', 'cong-bo', 'Công bố', 'Xây dựng độ đo thuần nhất và nâng cao độ tương phản ảnh mầu theo tiếp cận trực tiếp dựa trên đại số gia tử', 'Tạp chí Công nghệ Thông tin và Truyền thông, Tập V-2, số 18(38), 12/2017, tr. 19–32. Nguyễn Văn Quyền, Ngô Hoàng Huy, Nguyễn Cát Hồ, Trần Thái Sơn.'),
    ('2017', 'cong-bo', 'Công bố', 'Một phương pháp mới để nâng cao độ tương phản ảnh mầu theo hướng tiếp cận trực tiếp', 'Tạp chí Công nghệ Thông tin và Truyền thông, Tập V-1, số 17(37), 06/2017, tr. 59–74. Nguyễn Văn Quyền, Trần Thái Sơn, Nguyễn Tân Ân, Ngô Hoàng Huy, Đặng Duy An.'),
    ('2017', 'cong-bo', 'Công bố', 'Hai báo cáo tại Hội nghị FAIR X', 'Chuẩn hóa dữ liệu đặc trưng ảnh mức thấp trong truy vấn ảnh theo nội dung; phương pháp hiệu quả xác định điểm đánh dấu cao độ và hồi quy phi tuyến tổng hợp thanh điệu âm tiết tiếng Việt. Nhà xuất bản Khoa học tự nhiên và Công nghệ.'),
    ('2016', 'cong-bo', 'Công bố', 'Learning Interaction Measure with Relevance Feedback in Image Retrieval', 'Journal of Computer Science and Cybernetics, 2016.'),
    ('2016', 'cong-bo', 'Sách', 'Lập trình C và hệ thống nhúng', 'Đồng tác giả, 175 trang. Nhà xuất bản Khoa học tự nhiên và Công nghệ, 2016. ISBN 978-604-913-462-3.'),
    ('2014', 'cong-bo', 'Công bố', 'Phương pháp phát hiện sự suy giảm vận tốc của xung siêu âm trong môi trường bê tông cọc khoan nhồi dựa trên logic mờ', 'Báo cáo tại Hội nghị khoa học quốc gia lần thứ VII về Nghiên cứu cơ bản và ứng dụng Công nghệ thông tin (FAIR 2014), Trường Đại học Công nghệ Thông tin và Truyền thông, Thái Nguyên, 19–20/6/2014. Ngô Hoàng Huy, Nguyễn Trịnh Nguyên, Nguyễn Thế Dũng, Nguyễn Đức Hải, Đỗ Xuân Thiệu, Nguyễn Tu Trung.'),
    ('2014', 'cong-bo', 'Công bố', 'Xây dựng mô hình trang trại chăn nuôi gia súc thông minh dựa trên kiến trúc hướng dịch vụ và mạng cảm biến không dây', 'Báo cáo tại Hội nghị khoa học quốc gia lần thứ VII về Nghiên cứu cơ bản và ứng dụng Công nghệ thông tin (FAIR 2014), Trường Đại học Công nghệ Thông tin và Truyền thông, Thái Nguyên, 19–20/6/2014. Nguyễn Trịnh Nguyên, Đỗ Xuân Thiệu, Ngô Hoàng Huy, Nguyễn Tu Trung, Nguyễn Đức Hải.'),
    ('2006', 'cong-bo', 'Sách', 'Lập trình Windows với C++', 'Đồng tác giả, 3 tập, 1 300 trang. Nhà xuất bản Giao thông Vận tải, 2006.'),
]
ACTIVITIES.sort(key=lambda a: -int(a[0][:4]))


# Lĩnh vực của từng công bố (khớp theo đầu tiêu đề). Một bài có thể thuộc nhiều lĩnh vực.
FIELDS = [('cbir', 'CBIR'), ('grs', 'GRS'), ('llm', 'LLM'), ('ha', 'HA'), ('khac', 'Khác')]
FIELD_NAME = {'cbir': 'Truy vấn ảnh theo nội dung (CBIR)', 'grs': 'Hệ gợi ý nhóm (GRS)', 'llm': 'Mô hình ngôn ngữ lớn (LLM)',
              'ha': 'Đại số gia tử (HA)', 'khac': 'Lĩnh vực khác'}
FIELD_OF = [
    ('Multi-view Image Dissimilarity', 'cbir'), ('Intuitionistic Fuzzy Preference Representations', 'grs'), ('Towards Open-Set Dermatology', 'cbir'), ('U-Norm', 'cbir'), ('Learning Linear Fusion Weights', 'cbir'), ('Certified Top-K', 'cbir'),
    ('A Novel Fusion Ranking Multi-Query', 'cbir'), ('Nonlinear Fusion of Multiple', 'cbir'), ('Combining EMR', 'cbir'),
    ('Efficient Content-based Image Retrieval', 'cbir'), ('Enhancing the Performance of Manifold Ranking', 'cbir'),
    ('A Modified Efficient Manifold Ranking', 'cbir'), ('A Novel Non-Gaussian Feature', 'cbir'),
    ('Learning Interaction Measure', 'cbir'), ('Ba báo cáo tại Hội nghị FAIR 2024', 'cbir khac'), ('Hai báo cáo tại Hội nghị FAIR X', 'cbir khac'),
    ('Consensus-Driven Group Recommendation', 'grs'), ('Jaccard-Integrated Collaborative', 'grs'),
    ('Evaluating Open-Weight Language Models', 'llm'), ('Reliability-Oriented Vietnamese Legal', 'llm'), ('A RabbitMQ-Driven Microservice', 'llm'),
    ('Multichannel Image Contrast', 'ha'), ('Về một hệ luật ngôn ngữ xây dựng toán tử Hint', 'ha'), ('Về một hệ luật ngôn ngữ xây dựng toán tử Hint và áp dụng tro', 'ha'), ('Một phương pháp mới để nâng cao độ tương phản', 'ha'), ('Xây dựng độ đo thuần nhất và nâng cao', 'ha'),
    ('Enhancing Remote Sensing Image Contrast', 'ha'), ('Hedge-algebra linguistic risk triage', 'ha'),
]


def field_of(title):
    for k, f in FIELD_OF:
        if title.startswith(k):
            return f
    return 'khac'


TRANG_THAI = [('xuat-ban', 'Đã xuất bản'), ('bao-cao', 'Đã báo cáo'), ('chap-nhan', 'Được chấp nhận'), ('phan-bien', 'Đang phản biện'), ('ban-thao', 'Bản thảo (preprint)'), ('sach', 'Sách')]
SLIDE_CONG_BO = {}

# Phần "Giới thiệu bài báo" mở rộng (bấm để xem) cho một số công bố
GIOI_THIEU_CONG_BO = {
    'Về một hệ luật ngôn ngữ xây dựng toán tử Hint và áp dụng trong nâng cao độ tương phản ảnh mầu (bản có thực nghiệm)': '''
<p class="gt-ht">Bản mở rộng của <a href="#cb-ve-mot-he-luat-ngon-ngu">bài cùng tên trên Tạp chí Khoa học ĐH Hải Phòng (01/2020)</a>, thêm đồng tác giả và phần thực nghiệm. Phần lý thuyết (hệ 7 luật, Mệnh đề 3.1) giống bài đó.</p>
<h4>Điểm khác so với bản Hải Phòng</h4>
<ul>
<li><strong>Thuật toán 1.</strong> Quy trình bốn bước áp dụng toán tử Hint dựng từ hệ 7 luật cho từng kênh ảnh: chuẩn hóa độ xám về [0, 1] theo [L<sub>k,min</sub>, L<sub>k,max</sub>], tính độ xám nâng cao bằng Hint, rồi đưa về thang gốc; độ phức tạp O(M·N).</li>
<li><strong>Thực nghiệm.</strong> 24 ảnh màu sáng hoặc tương phản thấp của bộ TID2013, trên RGB và HSV, so với bốn phương pháp gián tiếp ESIHE, RICE, GHMF, ROHIM; minh họa trên ba ảnh I02, I10, I24.</li>
<li><strong>Nhận xét của tác giả.</strong> Bằng mắt, ảnh ra của Hint có màu tươi và rõ hơn, lộ nhiều chi tiết hơn ở các vùng đánh dấu.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h7.webp" width="1600" height="791" loading="lazy" alt="Ảnh I02 của TID2013 và ảnh kết quả của ESIHE, RICE, GHMF, ROHIM và Hint"><figcaption>Ảnh I02 (TID2013) và kết quả của các phương pháp; bài dùng cùng bộ ảnh so sánh với bài Applied Soft Computing 2019 (hình từ bài 2019, © Elsevier B.V.).</figcaption></figure>
<h4>Kết luận</h4>
<p>Cùng kết luận với bản Hải Phòng: toán tử Hint của bài <a href="#cb-multichannel-image-contrast-enhancement-based-on">Applied Soft Computing 2019</a> thỏa luôn hệ 7 luật hai gia tử, nên mở rộng hệ luật chưa chắc cho kết quả tốt hơn.</p>
''',
    'Về một hệ luật ngôn ngữ xây dựng toán tử Hint': '''
<p class="gt-ht">Bài bổ sung cho bài <a href="#cb-multichannel-image-contrast-enhancement-based-on">Applied Soft Computing 2019</a> (Ngô Hoàng Huy, Nguyễn Cát Hồ, Nguyễn Văn Quyền), nơi toán tử Hint được đề xuất. Tạp chí Khoa học, Trường Đại học Hải Phòng, số 1, tháng 1/2020, tr. 49–58.</p>
<h4>Câu hỏi của bài</h4>
<p>Toán tử Hint trong bài 2019 được dựng từ hệ 5 luật chỉ dùng một gia tử <em>very</em>: "nếu x là 0 thì y là 0; x là c<sup>−</sup> thì y là very c<sup>−</sup>; x là W thì y là W; x là c<sup>+</sup> thì y là very c<sup>+</sup>; x là 1 thì y là 1". Nếu chuyên gia mô tả kỹ hơn bằng nhiều gia tử hơn, toán tử có thay đổi, có tốt hơn không?</p>
<h4>Nền tảng dùng lại</h4>
<ul>
<li>Đại số gia tử tuyến tính, hàm độ đo tính mờ fm, hàm dấu sign và ánh xạ định lượng ngữ nghĩa v (Định nghĩa 2.1–2.3, Mệnh đề 2.1–2.3).</li>
<li>Phương pháp giải hệ luật bằng nội suy trên siêu mặt ngữ nghĩa S<sub>norm</sub>.</li>
<li>Định nghĩa toán tử HAINT và Định lý 1 của bài 2019: với m = β<sub>Y</sub><sup>2</sup>/β<sub>X</sub> &lt; 1, Hint có dạng tường minh theo γ = log((1 − mβ<sub>X</sub>)/(1 + mβ<sub>X</sub>)) / log((1 − β<sub>X</sub>)/(1 + β<sub>X</sub>)).</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-hint-duong-cong.webp" width="1650" height="690" loading="lazy" alt="Minh họa: đồ thị hàm Hint dạng chữ S so với đường y bằng x cho hai bộ tham số"><figcaption>Minh họa: đường cong Hint tính theo công thức (7)–(8) của bài với hai bộ tham số; càng xa θ, điểm tối càng tối hơn và điểm sáng càng sáng hơn. Bài báo có hai hình tương tự (Hình 1, 2).</figcaption></figure>
<h4>Hệ 7 luật với hai gia tử</h4>
<div class="gt-ct">R<sub>1</sub>–R<sub>3</sub>: c<sup>−</sup> → c<sup>−</sup>, c<sup>+</sup> → c<sup>+</sup>, W → W; &nbsp; R<sub>4</sub>: low → very low; &nbsp; R<sub>5</sub>: high → very high; &nbsp; R<sub>6</sub>: little low → low; &nbsp; R<sub>7</sub>: little high → high &nbsp; (kèm điều kiện v<sub>Y</sub>(y) ≤ v<sub>X</sub>(x))</div>
<div class="gt-dl"><p><strong>Mệnh đề 3.1.</strong> Với β<sub>X</sub> ∈ (β<sub>Y</sub><sup>2</sup>, 1) và m = β<sub>Y</sub><sup>2</sup>/β<sub>X</sub>, nếu β<sub>Y</sub> ∈ [0,7; 1) thì F(v<sub>X</sub>(little low)) &gt; v<sub>Y</sub>(low), đồng thời v<sub>Y</sub>(little low) &gt; F(v<sub>X</sub>(little low)). Nói cách khác, chính toán tử Hint của bài 2019 đã thỏa luôn hai luật mới R<sub>6</sub> và R<sub>7</sub>.</p>
<p>Chứng minh dùng bất đẳng thức Bernoulli với 0 &lt; γ &lt; m và đưa về điều kiện β<sub>Y</sub><sup>3</sup> + 2β<sub>Y</sub><sup>2</sup> + β<sub>Y</sub> ≥ 2, đúng khi β<sub>Y</sub> ≥ 0,7. Nhận xét sau mệnh đề cho thấy có thể nới miền thành β<sub>Y</sub> ∈ [0,6321; 1), kiểm tra bằng đồ thị hai vế của bất đẳng thức (19).</p></div>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/hint7-h3.webp" width="1200" height="685" loading="lazy" alt="Đồ thị hai hàm số vế trái và vế phải của bất đẳng thức 19"><figcaption>Hình 3 của bài: đồ thị hai vế của bất đẳng thức (19), dùng để kiểm tra miền tham số.</figcaption></figure>
<h4>Kết luận</h4>
<p>Hint dựng từ hệ 7 luật hai gia tử cho kết quả tăng độ tương phản tương đương Hint dựng từ hệ 5 luật một gia tử. Thêm luật và gia tử chưa chắc làm toán tử tốt hơn; hệ 5 luật của bài 2019 là đủ, và điều đó củng cố cách chọn tham số đơn giản của bài 2019.</p>
''',
    'Phương pháp phát hiện sự suy giảm vận tốc ': '''
<p class="gt-ht">Báo cáo tại Hội nghị khoa học quốc gia lần thứ VII về Nghiên cứu cơ bản và ứng dụng Công nghệ thông tin (FAIR 2014), Trường Đại học Công nghệ Thông tin và Truyền thông, Đại học Thái Nguyên, 19–20/6/2014. Hình lấy từ bài báo.</p>
<h4>Bài toán</h4>
<p>Cọc khoan nhồi là phần móng nằm sâu trong đất, không nhìn thấy sau khi đổ bê tông. Phương pháp siêu âm xuyên lỗ (CSL, Crosshole Sonic Logging) thả đầu phát và đầu thu xuống các ống đặt sẵn trong cọc, đo thời gian xung siêu âm truyền qua bê tông ở từng độ sâu. Bê tông đồng nhất cho vận tốc ổn định; vận tốc giảm đột ngột (thường hơn 20%) báo hiệu khuyết tật như rỗng, nứt, lẫn bùn đất. Việc đọc biểu đồ và đánh dấu các đoạn suy giảm thường làm thủ công theo kinh nghiệm kỹ sư. Bài báo tự động hóa bước này bằng logic mờ.</p>
<div class="gt-bang"><table><thead><tr><th>Vận tốc âm (m/s)</th><th>&lt; 2000</th><th>2000–3000</th><th>3000–3500</th><th>3500–4000</th><th>&gt; 4000</th></tr></thead><tbody>
<tr><td>Chất lượng bê tông</td><td>Rất kém</td><td>Kém</td><td>Trung bình</td><td>Tốt</td><td>Rất tốt</td></tr>
<tr><td>Cấp chất lượng cọc</td><td>V</td><td>IV</td><td>III</td><td>II</td><td>I</td></tr>
</tbody></table></div>
<p>Bảng trên là phân loại theo tiêu chuẩn ASTM D6760 mà bài báo dùng làm điểm xuất phát.</p>
<h4>Quy trình đề xuất</h4>
<ul>
<li><strong>Xác định thời gian đến FAT.</strong> Thời gian đến đầu tiên (FAT) là khoảng từ lúc phát xung đến lúc đầu thu nhận tín hiệu đầu tiên. Bài báo dùng hai cửa sổ trượt, một dài và một ngắn nằm bên phải, dịch dần theo từng mẫu; FAT được đặt tại thời điểm tỉ số biên độ trung bình của hai cửa sổ vượt ngưỡng.</li>
<li><strong>Dựng biểu đồ vận tốc.</strong> Tại mỗi độ sâu, vận tốc bằng khoảng cách giữa tâm hai ống đo chia cho FAT; vẽ vận tốc theo chiều sâu cọc.</li>
<li><strong>Mờ hóa theo kinh nghiệm chuyên gia.</strong> Năm nhãn chất lượng (rất kém, kém, trung bình, tốt, rất tốt) được biểu diễn bằng năm hàm thuộc hình thang, cho phép các khoảng chồng lên nhau thay vì cắt cứng như bảng tiêu chuẩn.</li>
<li><strong>Vận tốc đại diện cho từng nhãn.</strong> Sau khi phân hoạch dữ liệu, mỗi tập mờ có một vận tốc đại diện V<sub>tb</sub>, tính theo một trong ba cách: trung bình, trung vị hoặc trọng tâm (trung bình có trọng số là độ thuộc).</li>
<li><strong>Sáu luật đánh giá.</strong> Đánh dấu độ sâu không đo được; gán nhãn rất kém, kém, rất tốt theo khoảng; với nhãn trung bình và tốt, nếu vận tốc tại độ sâu đó thấp hơn một tỉ lệ của V<sub>tb</sub> của tập thì báo suy giảm vận tốc từ 20% trở lên.</li>
</ul>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/f14-sa-fat.webp" width="532" height="416" loading="lazy" alt="Đồ thị một xung siêu âm với khoảng thời gian đến FAT được đánh dấu"><figcaption>Hình 1. Giá trị FAT của một xung siêu âm.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/f14-sa-ong.webp" width="419" height="96" loading="lazy" alt="Sơ đồ bố trí 2, 3, 4 ống đo siêu âm trong cọc và cọc barrette"><figcaption>Hình 2. Bố trí ống đo: A1 cọc đường kính đến 60 cm (2 ống); A2 từ 60 đến 100 cm (3 ống); A3 trên 100 cm (từ 4 ống); A4 cọc barrette.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-sa-cua-so.webp" width="604" height="196" loading="lazy" alt="Phương pháp hai cửa sổ dài và ngắn trượt trên tín hiệu siêu âm"><figcaption>Hình 3. Phương pháp cửa sổ xác định FAT.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/f14-sa-frame.webp" width="1335" height="190" loading="lazy" alt="Ba khung tín hiệu ở ba độ sâu khác nhau với ba giá trị FAT"><figcaption>Hình 4. Ba khung tín hiệu ở các độ sâu khác nhau, ứng với ba giá trị FAT khác nhau.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-sa-ham-thuoc.webp" width="798" height="230" loading="lazy" alt="Năm hàm thuộc hình thang cho các nhãn chất lượng bê tông theo vận tốc"><figcaption>Hình 8. Thiết kế hàm thuộc hình thang cho năm nhãn chất lượng theo vận tốc (0–6000 m/s).</figcaption></figure>
<h4>Thực nghiệm tại hiện trường</h4>
<p>Thiết bị gồm máy tính, card số hóa 12 bit, tốc độ lấy mẫu 500.000 mẫu/giây, bộ phát xung 200–800 V, bộ thu và bộ kéo cáp; mỗi khung tín hiệu có 294 mẫu. Dữ liệu lấy từ ba cọc thật: N17 và N09 (công trình Kim Văn – Kim Lũ) và CN140-303 (công trình Nam Đô Complex), mặt cắt 2–4, khoảng cách hai ống 1,17–1,2 m.</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/f14-sa-van-toc.webp" width="1293" height="590" loading="lazy" alt="Biểu đồ thời gian đến và biểu đồ vận tốc theo độ sâu của ba cọc N17, N09 và CN140-303"><figcaption>Biểu đồ thời gian đến FAT theo độ sâu và biểu đồ vận tốc sóng của ba cọc N17, N09, CN140-303.</figcaption></figure>
<ul>
<li><strong>Cọc N17.</strong> Từ 4,03 m đến 61,95 m vận tốc trên 4000 m/s, xếp loại rất tốt; bê tông tương đối đồng nhất, đủ điều kiện sử dụng.</li>
<li><strong>Cọc CN140-303.</strong> Từ 4,03 m đến 19,4 m trên 4000 m/s (rất tốt), từ 19,4 m đến 41 m khoảng 3700–4000 m/s (tốt). Thuật toán tự đánh dấu các đoạn suy giảm vận tốc ở 14–23 m và 23–30,5 m, nhìn rõ trên xung tại độ sâu 29,5 m.</li>
</ul>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-sa-suy-giam.webp" width="855" height="650" loading="lazy" alt="Biểu đồ vận tốc cọc CN140-303 với các vị trí suy giảm vận tốc được đánh dấu bằng đường đỏ"><figcaption>Cọc CN140-303: (a) vận tốc theo toàn bộ chiều sâu; (b), (c) các đoạn 14–23 m và 23–30,5 m có suy giảm vận tốc, được thuật toán đánh dấu.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/f14-sa-xung-295.webp" width="360" height="120" loading="lazy" alt="Xung siêu âm tại độ sâu 29,5 m có suy giảm vận tốc"><figcaption>Xung siêu âm tại độ sâu 29,5 m, nơi xuất hiện suy giảm vận tốc.</figcaption></figure>
<h4>Ý nghĩa</h4>
<p>Biểu diễn nhãn chất lượng bằng tập mờ là lựa chọn tự nhiên vì ranh giới giữa các mức vận tốc vốn không cứng. Cách tính vận tốc đại diện theo trọng tâm, trung bình hay trung vị cho phép so sánh từng độ sâu với chuẩn của chính cọc đó, thay vì một ngưỡng cố định. Kết quả vẫn là công cụ hỗ trợ: chẩn đoán cuối cùng do kỹ sư kiểm định đưa ra.</p>
''',
    'Xây dựng mô hình trang trại chăn nuôi gi': '''
<p class="gt-ht">Báo cáo tại Hội nghị khoa học quốc gia lần thứ VII về Nghiên cứu cơ bản và ứng dụng Công nghệ thông tin (FAIR 2014), Trường Đại học Công nghệ Thông tin và Truyền thông, Đại học Thái Nguyên, 19–20/6/2014. Hình lấy từ bài báo.</p>
<h4>Bài toán</h4>
<p>Chăn nuôi gia súc quy mô trang trại cần giữ ánh sáng, nhiệt độ, độ ẩm và nồng độ CO<sub>2</sub> trong chuồng ở mức phù hợp, đồng thời theo dõi đàn và phát hiện sớm sự cố. Làm thủ công thì tốn người và phản ứng chậm. Bài báo đề xuất mô hình trang trại thông minh: mạng cảm biến không dây và camera thu thập dữ liệu, máy chủ tự điều khiển thiết bị và cảnh báo, người nuôi theo dõi và điều khiển mọi lúc mọi nơi qua web hoặc điện thoại.</p>
<h4>Kiến trúc ba tầng theo hướng dịch vụ</h4>
<ul>
<li><strong>Tầng vật lý.</strong> Cảm biến môi trường (ánh sáng, nhiệt độ, độ ẩm, CO<sub>2</sub>) trên các nút PSoC tạo thành mạng không dây; camera trong chuồng theo dõi đàn, camera ngoài chống trộm và cháy; các thiết bị điều khiển như đèn, máy tạo ẩm, điều hòa, quạt thông gió.</li>
<li><strong>Tầng trung gian.</strong> Năm thành phần: quản lý cảm biến, quản lý dữ liệu video, quản lý thiết bị, cơ sở dữ liệu trang trại và máy chủ quản lý. Máy chủ định kỳ so sánh dữ liệu đo với giá trị chuẩn để điều khiển thiết bị.</li>
<li><strong>Tầng ứng dụng.</strong> Dịch vụ cho máy tính, web, PDA và điện thoại thông minh; thêm hệ thống thông tin quản lý đàn lợn.</li>
</ul>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-cn-kien-truc.webp" width="659" height="315" loading="lazy" alt="Cấu trúc ba tầng của hệ thống trang trại: tầng vật lý, tầng giữa và tầng ứng dụng"><figcaption>Hình 4. Cấu trúc hệ thống trang trại chăn nuôi gia súc.</figcaption></figure>
<h4>Các dịch vụ</h4>
<ul>
<li><strong>Giám sát môi trường.</strong> Cảm biến gửi dữ liệu định kỳ; bộ quản lý cảm biến tách giá trị, chuẩn hóa đơn vị và ghi vào cơ sở dữ liệu để hiển thị cho người dùng.</li>
<li><strong>Giám sát video.</strong> Video từ camera được phát trực tuyến qua web theo thời gian thực.</li>
<li><strong>Điều khiển thiết bị tự động và bằng tay.</strong> Khi giá trị đo lệch khỏi chuẩn, máy chủ kiểm tra trạng thái thiết bị và bật, tắt cho phù hợp; người dùng cũng có thể ra lệnh qua giao diện.</li>
<li><strong>Cảnh báo nguy hiểm.</strong> Báo cho người nuôi theo thời gian thực khi thời tiết hay trạng thái trang trại thay đổi bất thường, kèm đề xuất biện pháp khẩn cấp.</li>
</ul>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-cn-moi-truong.webp" width="633" height="283" loading="lazy" alt="Sơ đồ tuần tự dịch vụ giám sát môi trường"><figcaption>Hình 5. Quy trình dịch vụ giám sát môi trường.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-cn-video.webp" width="632" height="246" loading="lazy" alt="Sơ đồ tuần tự dịch vụ giám sát video"><figcaption>Hình 6. Quy trình dịch vụ giám sát video.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/f14-cn-tu-dong.webp" width="394" height="476" loading="lazy" alt="Sơ đồ tuần tự dịch vụ điều khiển tự động thiết bị"><figcaption>Hình 7. Quy trình dịch vụ điều khiển tự động thiết bị.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-cn-canh-bao.webp" width="567" height="329" loading="lazy" alt="Sơ đồ tuần tự so sánh dữ liệu cảm biến với giá trị chuẩn và thông báo người dùng"><figcaption>Quy trình so sánh dữ liệu cảm biến với giá trị chuẩn rồi thông báo người dùng.</figcaption></figure>
<h4>Mạng cảm biến không dây trên PSoC</h4>
<p>Mỗi nút cảm biến dùng vi mạch PSoC của Cypress, vốn có sẵn các khối tương tự và số bên trong nên không cần mạch ngoài ngoài cảm biến: tín hiệu đi qua bộ đệm, khuếch đại, lọc, ADC rồi SPI tới mô-đun vô tuyến CyFi ở băng tần 2,4 GHz (trải phổ trực tiếp DSSS, tốc độ 250 Kbps hoặc 1 Mbps). Các nút nối theo mạng hình sao về một trung tâm (hub); cấu hình đơn giản, đổi lại các nút không liên lạc trực tiếp với nhau.</p>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/f14-cn-nut.webp" width="730" height="181" loading="lazy" alt="Sơ đồ nút cảm biến PSoC: cảm biến, bộ đệm, khuếch đại, lọc, ADC, SPI, mô-đun RF"><figcaption>Hình 11. Nút cảm biến sử dụng PSoC.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/f14-cn-sao.webp" width="350" height="259" loading="lazy" alt="Mạng hình sao gồm năm nút cảm biến nối về một hub"><figcaption>Hình 12. Mạng hình sao.</figcaption></figure>
<h4>Triển khai thử nghiệm</h4>
<p>Hệ thống được xây dựng và chạy thử tại trang trại nuôi lợn của hợp tác xã Cổ Đông, Sơn Tây, Hà Nội, giúp chủ trang trại theo dõi và điều khiển môi trường chuồng nuôi từ xa.</p>
''',
    'Một phương pháp mới để nâng cao độ tương phản': '''
<p class="gt-ht">Phần giới thiệu dựa trên Luận án tiến sĩ của Nguyễn Văn Quyền (Học viện Khoa học và Công nghệ, 2019), mục 2.1, nơi trình bày chi tiết kết quả của bài này. Hình lấy từ luận án.</p>
<h4>Bài toán</h4>
<p>Phương pháp tăng độ tương phản trực tiếp của Cheng và cộng sự mờ hóa mỗi kênh ảnh bằng một hàm chữ S dựa trên <em>một</em> dải động mức xám lấy từ lược đồ xám của kênh. Lược đồ xám của ảnh màu thường nhiều đỉnh và thung lũng, nên một dải động duy nhất khó ước lượng và làm mất chi tiết ảnh ở các vùng có mức xám tập trung. Bài báo thay một dải động bằng <em>nhiều</em> dải động, ước lượng tự động nhờ phân cụm mờ, và ràng buộc các kênh với nhau.</p>
<h4>Đóng góp</h4>
<ul>
<li><strong>Lược đồ xám mờ.</strong> Phân cụm mờ C-means (FCM) cả tổ hợp kênh ảnh thành C cụm; với mỗi cụm c và kênh k, lược đồ xám mờ tại mức xám g là tổng độ thuộc cụm c của các điểm ảnh có mức xám g trên kênh k.</li>
<li><strong>Nhiều dải động mức xám.</strong> Thuật toán 2.1 cắt mỗi lược đồ xám mờ theo ngưỡng f<sub>cut</sub> để được một dải động [B<sub>1,c,k</sub>, B<sub>2,c,k</sub>] cho từng cụm trên từng kênh; độ phức tạp tồi nhất O(M·N·L).</li>
<li><strong>Phép biến đổi kênh ảnh F<sub>k</sub>.</strong> Kết hợp các phép chuẩn hóa theo dải động của từng cụm, rồi cắt về [0, 1]. Các kênh bị ràng buộc với nhau vì dùng chung bảng độ thuộc FCM.</li>
<li><strong>Quy trình tăng tương phản trên HSV.</strong> Biến đổi kênh S và V bằng F<sub>k</sub>, tính độ sáng xung quanh và hệ số khuếch đại theo Cheng, tăng tương phản rồi đổi ngược về RGB, giữ nguyên kênh màu H (Thuật toán 2.2, độ phức tạp O(M·N) nếu không tính FCM).</li>
</ul>
<div class="gt-dl"><p><strong>Định nghĩa 2.1 (lược đồ xám mờ) và Mệnh đề 2.1.</strong> Tổng các lược đồ xám mờ của C cụm trên một kênh đúng bằng lược đồ xám thông thường của kênh đó. Lược đồ xám phức tạp được khai triển thành tổng các lược đồ đơn giản, mỗi lược đồ tập trung quanh một đỉnh là thành phần của tâm cụm.</p></div>
<div class="gt-dl"><p><strong>Mệnh đề 2.2.</strong> Phép biến đổi F<sub>k</sub> bảo toàn thứ tự: điểm ảnh tối hơn không thể trở thành sáng hơn sau biến đổi, nên chi tiết của kênh ảnh đầu vào được giữ lại.</p></div>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la21.webp" width="1185" height="314" loading="lazy" alt="Lược đồ xám kênh R, độ thuộc cụm số 4 trên 5 và lược đồ xám mờ kênh R của cụm đó"><figcaption>Hình 2.1 (luận án). Ảnh #3: (a) lược đồ xám kênh R, nhiều đỉnh; (b) độ thuộc của các điểm ảnh vào cụm số 4/5; (c) lược đồ xám mờ kênh R của cụm 4/5, chỉ còn một đỉnh.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/qt-la22.webp" width="491" height="400" loading="lazy" alt="Lược đồ xám mờ kênh V của cụm số 1 ảnh #4"><figcaption>Hình 2.2 (luận án). Lược đồ xám mờ kênh V, cụm số 1 của ảnh #4 (C = 5).</figcaption></figure>
<h4>Thực nghiệm</h4>
<p>Sáu ảnh thử #1–#6, tham số f<sub>cut</sub> = 0,005 và C = 5, thực hiện đồng thời trên ba kênh R, G, B. Chỉ số H<sub>avg</sub> đo độ không chắc chắn của ảnh sau mờ hóa: cao hơn nghĩa là phép mờ hóa giữ được nhiều thông tin hơn.</p>
<div class="gt-bang"><table><thead><tr><th>H<sub>avg</sub> sau mờ hóa</th><th>#1</th><th>#2</th><th>#3</th><th>#4</th><th>#5</th><th>#6</th></tr></thead><tbody>
<tr><td>Một dải động (Cheng)</td><td>0,4478</td><td>0,6931</td><td>0,5736</td><td>0,5822</td><td>0,6227</td><td>0,3374</td></tr>
<tr class="gt-noi"><td>Nhiều dải động (đề xuất)</td><td>0,4950</td><td>0,7879</td><td>0,7200</td><td>0,7624</td><td>0,8157</td><td>0,3512</td></tr>
</tbody></table></div>
<p>Phương pháp đề xuất cao hơn ở cả sáu ảnh. Bằng mắt, các vùng đánh dấu trên ảnh mờ hóa của #1 và kênh B của #2 giữ chi tiết tốt hơn hẳn.</p>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/qt-la24.webp" width="905" height="334" loading="lazy" alt="Ảnh mờ hóa của ảnh #1 theo Cheng và theo thuật toán đề xuất"><figcaption>Hình 2.4 (luận án). Ảnh mờ hóa của #1: (a) một dải động; (b) thuật toán đề xuất. Vùng khung chữ nhật ở (a) mất chi tiết.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/qt-la25.webp" width="526" height="334" loading="lazy" alt="Kênh B của ảnh biến đổi theo Cheng và theo thuật toán đề xuất"><figcaption>Hình 2.5 (luận án). Kênh B của ảnh biến đổi: (a) một dải động; (b) thuật toán đề xuất.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la27.webp" width="1296" height="632" loading="lazy" alt="Sáu cặp ảnh mờ hóa: ảnh trái theo một dải động, ảnh phải theo thuật toán đề xuất"><figcaption>Hình 2.7 (luận án). Phép mờ hóa cho sáu ảnh thử; trong mỗi cặp, ảnh trái dùng một dải động, ảnh phải dùng thuật toán đề xuất.</figcaption></figure>
<h4>Các bài liên quan trong cùng hướng nghiên cứu</h4>
<ul>
<li><strong><a href="#cb-multichannel-image-contrast-enhancement-based-on">Applied Soft Computing 2019</a>.</strong> Phép biến đổi nhiều dải động của bài này trở thành toán tử mờ hóa F<sub>k</sub> trong thuật toán Hint-FC<sub>fz</sub>; ở đó FCM được áp dụng cho cả ảnh nhiều kênh, và độ sáng từng điểm được tăng cường bằng toán tử Hint dựng từ hệ luật ngôn ngữ.</li>
<li><strong><a href="#cb-ve-mot-he-luat-ngon-ngu">Bài 2020 về hệ 7 luật</a>.</strong> Bổ sung cho bài 2019: chứng minh Hint dựng từ hệ 5 luật (chỉ gia tử very) thỏa luôn hệ 7 luật có thêm gia tử little, và cho kết quả tương đương.</li>
</ul>
<h4>Ý nghĩa</h4>
<p>Phép biến đổi nhiều dải động là bước chuẩn bị cho toán tử tăng tương phản theo đại số gia tử: nó được dùng lại trong bài về độ đo thuần nhất (2017) và phát triển thành toán tử mờ hóa của bài Applied Soft Computing 2019.</p>
''',
    'Xây dựng độ đo thuần nhất và nâng cao độ': '''
<p class="gt-ht">Phần giới thiệu dựa trên Luận án tiến sĩ của Nguyễn Văn Quyền (Học viện Khoa học và Công nghệ, 2019), chương 3, nơi trình bày chi tiết kết quả của bài này. Hình lấy từ luận án.</p>
<h4>Bài toán</h4>
<p>Trong phương pháp tăng độ tương phản trực tiếp, độ thuần nhất tại từng điểm ảnh quyết định độ sáng xung quanh và mức khuếch đại, nên quyết định chất lượng ảnh ra. Cheng và cộng sự (2003) gộp bốn đặc trưng địa phương (gradient E, entropy H, độ lệch chuẩn V, mô men bậc bốn R<sub>4</sub>) bằng một công thức cố định. Với ảnh màu, công thức này cho độ thuần nhất không trơn vì entropy địa phương rất nhạy với nhiễu, làm ảnh kết quả bị loang ở các vùng phẳng như má, trán.</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la31.webp" width="896" height="364" loading="lazy" alt="Độ thuần nhất tính theo công thức gốc và ảnh tăng tương phản không trơn của ảnh #5"><figcaption>Hình 3.1 (luận án). Ảnh #5: (a) độ thuần nhất theo công thức gốc của Cheng; (b) ảnh tăng tương phản, không trơn ở các vùng khung chữ nhật.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la32.webp" width="896" height="364" loading="lazy" alt="Entropy địa phương và độ lệch chuẩn địa phương của ảnh #5"><figcaption>Hình 3.2 (luận án). (a) Entropy địa phương H<sub>ij</sub>, rất nhiễu; (b) độ lệch chuẩn địa phương V<sub>ij</sub> trên ba kênh R, G, B của ảnh #5.</figcaption></figure>
<p>Độ thuần nhất thực chất là một giá trị mờ, tuân theo luật kiểu "nếu <em>phủ định gradient</em> cao và <em>phủ định entropy</em> cao thì độ thuần nhất cao". Vì vậy có thể dùng lập luận mờ để tính nó.</p>
<h4>Từ toán tử t-norm đến đại số gia tử</h4>
<ul>
<li><strong>Bước 1: t-norm.</strong> Thay phép gộp gốc bằng một phép nhân các đặc trưng đã lấy phần bù, rồi mở rộng phép nhân thành sáu toán tử t-norm HO<sub>1</sub>–HO<sub>6</sub> (có Yager). Các phép gộp này bảo toàn thứ tự và cho ảnh kết quả trơn.</li>
<li><strong>Bước 2: hệ luật và đại số gia tử (HA-HRM).</strong> Dựng ba đại số gia tử cho phủ định gradient, phủ định entropy và độ thuần nhất, với hai gia tử <em>very</em> và <em>little</em>. Hệ 12 luật như "nếu phủ định gradient là rất cao VÀ phủ định entropy là cao thì độ thuần nhất là rất cao" được định lượng thành 12 mốc nội suy trên [0, 1]<sup>2</sup>. Hàm T<sub>HA</sub> là phép nội suy tuyến tính từng khúc qua các mốc đó.</li>
</ul>
<div class="gt-bang"><table><thead><tr><th>Luật</th><th>Phủ định gradient</th><th>Phủ định entropy</th><th>Độ thuần nhất</th></tr></thead><tbody><tr><td>R1</td><td>rất cao</td><td>cao</td><td>rất cao</td></tr><tr><td>R2</td><td>rất thấp</td><td>thấp</td><td>rất thấp</td></tr><tr><td>R3</td><td>cao</td><td>rất cao</td><td>rất cao</td></tr><tr><td>R4</td><td>thấp</td><td>rất thấp</td><td>rất thấp</td></tr><tr><td>R5</td><td>cao</td><td>cao</td><td>cao</td></tr><tr><td>R6</td><td>thấp</td><td>thấp</td><td>thấp</td></tr><tr><td>R7</td><td>hơi cao</td><td>cao</td><td>hơi cao</td></tr><tr><td>R8</td><td>hơi thấp</td><td>thấp</td><td>hơi thấp</td></tr><tr><td>R9</td><td>cao</td><td>hơi cao</td><td>hơi cao</td></tr><tr><td>R10</td><td>thấp</td><td>hơi thấp</td><td>hơi thấp</td></tr><tr><td>R11</td><td>rất cao</td><td>rất cao</td><td>rất cao</td></tr><tr><td>R12</td><td>rất thấp</td><td>rất thấp</td><td>rất rất thấp</td></tr></tbody></table></div>
<p>Hệ 12 luật dùng trong bài (theo bản thảo sửa theo phản biện, 14/10/2017): mỗi luật có dạng "nếu phủ định gradient là … VÀ phủ định entropy là … thì độ thuần nhất là …"; ba đại số gia tử dùng hai gia tử very (V) và little (L).</p>
<div class="gt-dl"><p><strong>Mệnh đề 3.2.</strong> Hàm T<sub>HA</sub> bảo toàn thứ tự trên [0, 1]<sup>2</sup>, vì toán tử AND và các ánh xạ định lượng ngữ nghĩa đều bảo toàn thứ tự, và phép nội suy tuyến tính từng khúc giữ tính chất đó giữa các mốc.</p></div>
<p>Độ thuần nhất HA-HRM tại mỗi điểm ảnh dùng T<sub>HA</sub> (với AND là phép nhân) thay cho phép gộp gradient và entropy, rồi chuẩn hóa (Thuật toán 3.1, độ phức tạp O(M·N)).</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la33.webp" width="896" height="364" loading="lazy" alt="Độ thuần nhất theo phép gộp t-norm và ảnh tăng tương phản trơn"><figcaption>Hình 3.3 (luận án). (a) Độ thuần nhất theo phép gộp dạng tích; (b) ảnh tăng tương phản trơn hơn.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/qt-la34.webp" width="872" height="334" loading="lazy" alt="Độ thuần nhất kênh V của ảnh #5 theo Cheng và theo đại số gia tử"><figcaption>Hình 3.4 (luận án). Độ thuần nhất kênh V của ảnh #5: (a) theo Cheng; (b) theo HA-HRM.</figcaption></figure>
<h4>Quy trình tăng tương phản</h4>
<p>Thuật toán 3.2 làm việc trên HSV:</p>
<ul>
<li>Ước lượng nhiều dải động mức xám của kênh S và V bằng FCM (C = 5, f<sub>cut</sub> = 0,005) và biến đổi kênh bằng hàm chữ S.</li>
<li>Tính độ thuần nhất HA-HRM, độ sáng xung quanh và hệ số khuếch đại.</li>
<li>Tăng tương phản rồi đổi về RGB.</li>
</ul>
<p>Độ phức tạp là O(M·N); tham số đại số gia tử đều đặt 0,5.</p>
<h4>Thực nghiệm</h4>
<p>Sáu ảnh thử #1–#6. So sánh HA-HRM với sáu phép gộp t-norm HO<sub>1</sub>–HO<sub>6</sub> theo độ tương phản trung bình CM trên từng kênh và entropy E<sub>avg</sub> (cao hơn là tốt).</p>
<div class="gt-bang"><table><thead><tr><th>Chỉ số, phép gộp</th><th>#1</th><th>#2</th><th>#3</th><th>#4</th><th>#5</th><th>#6</th></tr></thead><tbody>
<tr><td>CM<sub>R</sub>, t-norm tốt nhất</td><td>0,3692</td><td>0,1806</td><td>0,1688</td><td>0,2002</td><td>0,2160</td><td>0,1494</td></tr>
<tr class="gt-noi"><td>CM<sub>R</sub>, HA-HRM</td><td>0,3889</td><td>0,1813</td><td>0,1802</td><td>0,2065</td><td>0,2161</td><td>0,1505</td></tr>
<tr><td>CM<sub>B</sub>, t-norm tốt nhất</td><td>0,4200</td><td>0,1851</td><td>0,1869</td><td>0,2126</td><td>0,2176</td><td>0,1498</td></tr>
<tr class="gt-noi"><td>CM<sub>B</sub>, HA-HRM</td><td>0,4418</td><td>0,1860</td><td>0,2048</td><td>0,2194</td><td>0,2177</td><td>0,1626</td></tr>
<tr><td>E<sub>avg</sub>, t-norm tốt nhất</td><td>6,1175</td><td>7,2758</td><td>7,3154</td><td>7,5641</td><td>7,4168</td><td>4,2239</td></tr>
<tr class="gt-noi"><td>E<sub>avg</sub>, HA-HRM</td><td>6,1509</td><td>7,3862</td><td>7,5124</td><td>7,6307</td><td>7,5833</td><td>4,3675</td></tr>
</tbody></table></div>
<ul>
<li>HA-HRM cho CM cao hơn mọi phép gộp t-norm trên cả ba kênh R, G, B ở cả sáu ảnh, và E<sub>avg</sub> cao hơn ở cả sáu ảnh.</li>
<li>Theo H<sub>avg</sub> thì HA-HRM xấp xỉ các phép gộp t-norm, thấp hơn một chút ở một số ảnh.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/qt-la36.webp" width="1336" height="722" loading="lazy" alt="Sáu cặp ảnh kết quả: ảnh trái theo Cheng, ảnh phải theo thuật toán đề xuất với độ thuần nhất HA-HRM"><figcaption>Hình 3.6 (luận án). Ảnh kết quả cho #1–#6; trong mỗi cặp, ảnh trái theo Cheng, ảnh phải theo thuật toán đề xuất với HA-HRM.</figcaption></figure>
<h4>Ý nghĩa</h4>
<p>Đây là lần đầu độ thuần nhất ảnh được xây dựng từ một hệ luật ngôn ngữ giải bằng đại số gia tử, thay cho công thức gộp cố định. Ý tưởng tìm phép gộp tốt hơn cho độ thuần nhất được tiếp tục ở bài Applied Soft Computing 2019 với độ đo HO<sub>MP</sub>.</p>
''',
    'Multichannel Image Contrast Enhancement': '''
<h4>Bài toán</h4>
<p>Tăng độ tương phản ảnh màu theo <em>hướng trực tiếp</em>: thay đổi độ sáng tại từng điểm ảnh thay vì biến đổi lược đồ xám (hướng gián tiếp). Hướng trực tiếp hiệu quả hơn nhưng khó, vì phải giữ cân bằng giữa đặc trưng toàn cục và chi tiết cục bộ. Bài báo cho phép chuyên gia mô tả cách tăng tương phản bằng <em>luật ngôn ngữ</em> như "nếu độ sáng là thấp thì độ sáng mới là rất thấp", rồi dùng đại số gia tử để chuyển hệ luật đó thành một hàm chữ S số học tác động lên từng điểm ảnh.</p>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/ice-hint-tom-tat.webp" width="1100" height="1270" loading="lazy" alt="Tóm tắt đồ họa của bài báo: chuyên gia đưa hệ luật ngôn ngữ và tham số mờ; phân cụm mờ FCM trên toàn ảnh; dựng toán tử mờ hóa; tính độ thuần nhất HO_MP, độ sáng xung quanh, hằng số khuếch đại; áp dụng toán tử Hint cho từng kênh; ghép các kênh thành ảnh kết quả"><figcaption>Tóm tắt đồ họa (graphical abstract) của bài báo. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<h4>Bốn đóng góp</h4>
<ul>
<li><strong>Hình thức hóa bằng đại số gia tử.</strong> Miền từ của biến độ sáng được mô hình bằng đại số gia tử; chỉ cần vài tham số mờ là tính được ngữ nghĩa số của mọi từ, nên hệ luật của chuyên gia biến thành một lưới điểm trong [0, 1]<sup>2</sup> và giữ được tính đơn điệu.</li>
<li><strong>Toán tử tăng tương phản Hint.</strong> Phân rã bộ tăng tương phản trực tiếp thành các toán tử định nghĩa theo từng điểm ảnh; dựng Hint là hàm nội suy phi tuyến đi qua năm điểm của hệ luật và đối xứng quanh độ sáng trung hòa θ, có chứng minh (Bổ đề 1, Định lý 1–2).</li>
<li><strong>Độ đo thuần nhất HO<sub>MP</sub>.</strong> Sau khi thử hơn 30 cách kết hợp bốn thành phần độ đo của Cheng và cộng sự (2003), chọn phép Max-Product cho ảnh độ thuần nhất mượt hơn.</li>
<li><strong>Phân cụm mờ toàn ảnh.</strong> Lần đầu áp dụng phân cụm mờ C-means chuẩn (FCM) cho cả ảnh nhiều kênh trong bài toán này; hình chiếu các cụm lên từng kênh được gộp lại thành toán tử mờ hóa, giúp giữ đặc trưng vùng khi đổi độ sáng từng điểm.</li>
</ul>
<h4>Nền tảng đại số gia tử</h4>
<p>Miền từ của biến ngôn ngữ X được hình thức hóa thành cấu trúc thứ tự A<sub>X</sub> = (Dom(X), G, C, H, ≤) với hai từ nguyên thủy G = {c<sup>−</sup>, c<sup>+</sup>} (ví dụ tối, sáng), hằng C = {0, W, 1} (W là từ trung hòa) và tập gia tử H = H<sup>−</sup> ∪ H<sup>+</sup> như <em>rất</em> (V), <em>hơi</em> (L). Mỗi từ có dấu đại số quyết định gia tử làm nó tăng hay giảm; tập H(x) gồm các từ sinh từ x là mô hình tính mờ của x.</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h1.webp" width="1800" height="371" loading="lazy" alt="Hình 1: cấu trúc ngữ nghĩa nhiều mức của Dom(X) và cấu trúc tương ứng của các khoảng mờ của các từ"><figcaption>Hình 1. Cấu trúc ngữ nghĩa nhiều mức của Dom(X) (phần 1) và cấu trúc tương ứng các khoảng mờ ℑ(x) của các từ (phần 2). Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<p>Ánh xạ định lượng ngữ nghĩa (SQM) f đưa mỗi từ về một giá trị trong [0, 1] và mỗi H(x) về một khoảng mờ ℑ(x) có độ dài fm(x). Độ đo tính mờ thỏa các tiên đề:</p>
<div class="gt-ct">fm(c<sup>−</sup>) + fm(c<sup>+</sup>) = 1, &nbsp; Σ<sub>h∈H</sub> fm(hx) = fm(x), &nbsp; fm(hx) = μ(h)·fm(x), &nbsp; α + β = Σ<sub>h∈H</sub> μ(h) = 1.</div>
<p>Vì vậy khi biết vài tham số độc lập fm(c<sup>−</sup>), μ(h) là tính được ngữ nghĩa số và khoảng mờ của mọi từ, dù có vô số từ. Bài báo đưa công thức đệ quy tính f(x) và hai ví dụ: với fm(c<sup>−</sup>) = 0,45 và μ(V) = 0,55, từ "hơi rất sáng" (LVc<sup>+</sup>) có f ≈ 0,772, tương ứng độ sáng khoảng 197 trên thang 0–255.</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h2.webp" width="1708" height="304" loading="lazy" alt="Hình 2: một phần cấu trúc con của các khoảng mờ của một số từ nằm trong khoảng mờ của s"><figcaption>Hình 2. Một phần cấu trúc con các khoảng mờ trong ℑ(s) (Ví dụ 1 của bài báo). Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/ice-hint-h3.webp" width="1000" height="274" loading="lazy" alt="Hình 3: vị trí của khoảng mờ ℑ(LVc+) trong ℑ(Vc+)"><figcaption>Hình 3. Vị trí của ℑ(LVc<sup>+</sup>) trong ℑ(Vc<sup>+</sup>) (Ví dụ 2). Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<h4>Phân rã bộ tăng tương phản trực tiếp</h4>
<p>Trên mỗi kênh, bộ tăng tương phản được phân rã thành các toán tử định nghĩa theo từng điểm ảnh:</p>
<ul>
<li><strong>Mờ hóa F.</strong> Ánh xạ độ sáng về [0, 1] bằng một hàm tăng.</li>
<li><strong>Độ sáng xung quanh S.</strong> Tính độ sáng nền b trong cửa sổ quanh điểm ảnh.</li>
<li><strong>Độ đo tương phản C.</strong> c(b, l) = |l − b| / (l + b).</li>
<li><strong>Tăng tương phản CE.</strong> Thỏa CE(c) ≥ c.</li>
<li><strong>Bộ tăng tương phản CI.</strong> Giữ nguyên l = b, làm tối hơn khi l &lt; b, sáng hơn khi l &gt; b; viết được dưới dạng CI = C<sup>−1</sup> ∘ CE ∘ C.</li>
</ul>
<h4>Hệ luật và toán tử Hint</h4>
<p>Hệ luật chuyên gia dùng trong bài gồm năm luật nối độ sáng vào X với độ sáng ra Y:</p>
<div class="gt-ct">Nếu X là 0 thì Y là 0; &nbsp; X là c<sup>−</sup> thì Y là rất c<sup>−</sup>; &nbsp; X là W thì Y là W; &nbsp; X là c<sup>+</sup> thì Y là rất c<sup>+</sup>; &nbsp; X là 1 thì Y là 1.</div>
<p>Qua SQM, năm luật thành năm điểm (v<sub>X</sub>(x<sub>k</sub>), v<sub>Y</sub>(y<sub>k</sub>)) xác định gần đúng một hàm chữ S.</p>
<div class="gt-dl"><p><strong>Định nghĩa 1 (toán tử Hint).</strong> Hint là mọi hàm liên tục đi qua năm điểm lưới sinh từ hệ luật và là một bộ tăng tương phản đối với b = v<sub>X</sub>(W) = θ.</p></div>
<div class="gt-dl"><p><strong>Bổ đề 1.</strong> Với mọi a, τ ∈ (0, 1):</p>
<ul>
<li>(i) ((1 − a)/(1 + a))<sup>τ</sup> &lt; (1 − τa)/(1 + τa);</li>
<li>(ii) tồn tại γ = γ(a, τ) ∈ (0, 1) sao cho ((1 − a)/(1 + a))<sup>γ</sup> = (1 − τa)/(1 + τa), và γ &lt; τ; kèm các bất đẳng thức so sánh cho l ở hai phía của a.</li>
</ul>
<p>Bổ đề cho thấy phép mũ làm tương phản tăng mạnh hơn phép biến đổi tuyến tính.</p></div>
<p>Chọn tham số m = β<sub>Y</sub><sup>2</sup>/β<sub>X</sub> điều khiển mức tăng tương phản và dùng tính đối xứng của đại số gia tử quanh W (quy tắc θ-đối xứng R<sub>θ</sub>), chỉ cần định nghĩa Hint trên [0, θ] với CE(s) = s<sup>γ</sup>, γ = ln((1 − mβ<sub>X</sub>)/(1 + mβ<sub>X</sub>)) / ln((1 − β<sub>X</sub>)/(1 + β<sub>X</sub>)).</p>
<div class="gt-dl"><p><strong>Định lý 1.</strong></p>
<ul>
<li>(i) Hint<sub>θ</sub> là một bộ tăng tương phản, có dạng tường minh
<span class="gt-ct">Hint<sub>θ</sub>(l) = θ · (1 − CE(C(l)))/(1 + CE(C(l))) khi 0 &lt; l ≤ θ; &nbsp; Hint<sub>θ</sub>(l) = 1 − (1 − θ) · (1 − CE(C(l)))/(1 + CE(C(l))) khi θ &lt; l ≤ 1.</span></li>
<li>(ii) Hint<sub>θ</sub> là một phép nội suy phi tuyến đi qua đúng năm điểm của hệ luật. Tỉ số Hint<sub>θ</sub>(l)/l đạt max trên (0, v<sub>X</sub>(c<sup>−</sup>)) và min trên (v<sub>X</sub>(c<sup>−</sup>), θ) cùng bằng m; tương tự ở nửa sáng.</li>
</ul></div>
<div class="gt-dl"><p><strong>Định lý 2 (so với phương pháp Cheng 2003).</strong> Khi m bằng hằng số khuếch đại ξ của Cheng:</p>
<ul>
<li>(i) Mức tăng tương phản của Hint lớn hơn: (C(l))<sup>γ</sup> &gt; (C(l))<sup>ξ<sup>t</sup></sup> với mọi t ∈ [0, 1].</li>
<li>(ii) Trên khoảng nghĩa của "rất thấp" [0, v<sub>X</sub>(c<sup>−</sup>)], Hint<sub>θ</sub>(l) &lt; CI<sub>Ch</sub>(l), tức Hint làm vùng tối tối hơn, tăng tương phản tốt hơn.</li>
</ul>
<p>Ngoài ra, bài báo chỉ ra công thức của Cheng cho nửa sáng có thể vượt khỏi [0, 1], trong khi Hint đối xứng nên luôn nằm trong miền.</p></div>
<h4>Thuật toán Hint-FC<sub>fz</sub></h4>
<ul>
<li><strong>Bước 1.</strong> Phân cụm mờ cả ảnh RGB thành C cụm (FCM, p = 2). Trên mỗi kênh, tính lược đồ xám mờ của từng cụm và khoảng động [B<sub>ck1</sub>, B<sub>ck2</sub>], rồi lấy trung bình các phép chuẩn hóa theo cụm làm toán tử mờ hóa F<sub>k</sub>.</li>
<li><strong>Bước 2.</strong> Tính đặc trưng cục bộ trên F<sub>k</sub>(i<sub>k</sub>): độ sáng xung quanh δ (dùng HO<sub>MP</sub>) và hằng số khuếch đại ξ trong cửa sổ d × d.</li>
<li><strong>Bước 3.</strong> Đặt tham số mờ tại từng điểm: θ = δ<sub>k,ij</sub>, β<sub>X</sub> = 0,6, β<sub>Y</sub> = √(0,6·ξ<sub>k,ij</sub>), rồi tính γ và CE.</li>
<li><strong>Bước 4.</strong> Tính Hint<sub>θ</sub> theo Định lý 1 và đưa về thang độ sáng gốc.</li>
</ul>
<div class="gt-ct">HO<sub>MP</sub>(l, w) = max{E·H, V·R<sub>4</sub>} &nbsp; (E: biên độ gradient, V: độ lệch chuẩn, H: entropy, R<sub>4</sub>: độ nhọn, đều lấy phần bù và chuẩn hóa)</div>
<h4>Thực nghiệm</h4>
<p>Sáu ảnh thử (ba ảnh tối #1–#3, ba ảnh độ tương phản thấp I03, I04, I07) cho hai thí nghiệm đầu; 27 ảnh (thêm 24 ảnh của bộ TID2013) cho hai thí nghiệm sau. Tiêu chí: độ tương phản trung bình CM trên từng kênh, entropy E<sub>avg</sub> (càng cao càng nhiều chi tiết) và entropy mờ E<sub>linF</sub> (càng thấp tương phản toàn ảnh càng cao), kèm đánh giá bằng mắt.</p>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h4.webp" width="1600" height="812" loading="lazy" alt="Hình 4: sáu ảnh thử có độ tương phản thấp: ba ảnh tối và ba ảnh sáng"><figcaption>Hình 4. Sáu ảnh thử: ba ảnh tối #1–#3 và ba ảnh sáng I03, I04, I07. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h5.webp" width="1600" height="281" loading="lazy" alt="Hình 5: ảnh độ thuần nhất theo HO_Ch03 và theo HO_MP cùng ảnh kết quả tương ứng"><figcaption>Hình 5. (a) Ảnh độ thuần nhất của I04 theo HO<sub>Ch03</sub>; (b) kết quả Ch03 với HO<sub>Ch03</sub>; (c) độ thuần nhất theo HO<sub>MP</sub>, mượt và sáng hơn; (d) kết quả Ch03 với HO<sub>MP</sub>. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<figure class="minh-hoa gt-hinh gt-hinh--vua"><img src="assets/img/ice-hint-h6.webp" width="997" height="336" loading="lazy" alt="Hình 6: ảnh độ thuần nhất của I04 và hiệu độ sáng giữa ảnh kết quả Ch03 và ảnh gốc nhân 10"><figcaption>Hình 6. (a) Độ thuần nhất của I04 theo HO<sub>Ch03</sub>; (b) hiệu độ sáng giữa kết quả Ch03 và ảnh gốc, nhân 10 để dễ nhìn. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<ul>
<li><strong>Hint so với Ch03.</strong> Cùng độ đo tương phản và tham số: Hint cho CM cao hơn trên cả ba kênh R, G, B ở cả sáu ảnh, và tốt hơn Ch03 theo entropy ở hầu hết trường hợp.</li>
<li><strong>Tác dụng của phân cụm mờ (Hint-FC<sub>fz</sub> so với Hint).</strong> Tốt hơn ở cả sáu ảnh theo CM<sub>G</sub>, CM<sub>B</sub> và E<sub>avg</sub>; ví dụ ảnh I04: CM<sub>R</sub> 0,0909 so với 0,0216, E<sub>avg</sub> 7,643 so với 7,320.</li>
<li><strong>Hint-FC<sub>fz</sub> so với Ch03-FC<sub>fz</sub> (27 ảnh).</strong> Tốt hơn ở khoảng 96–100% số ảnh theo CM; trung bình CM tăng khoảng 7–10% trên RGB và hơn 220% trên HSV.</li>
<li><strong>So với bốn phương pháp gián tiếp</strong> ESIHE (2014), RICE (2015), GHMF (2015), ROHIM (2017) trên HSV: Hint-FC<sub>fz</sub> đạt E<sub>avg</sub> tốt nhất ở 17/27 ảnh; theo E<sub>linF</sub> thì GHMF thường tốt nhất (Hint-FC<sub>fz</sub> chỉ 2/27). Bằng mắt, ảnh của Hint-FC<sub>fz</sub> có màu tự nhiên hơn và lộ nhiều chi tiết hơn ở các vùng đánh dấu.</li>
</ul>
<div class="gt-bang"><table><thead><tr><th>Hint-FC<sub>fz</sub> so với Ch03-FC<sub>fz</sub>, trung bình 27 ảnh (%)</th><th>RGB</th><th>HSV</th></tr></thead><tbody>
<tr><td>CM kênh R</td><td>+10,34</td><td>+245,22</td></tr>
<tr><td>CM kênh G</td><td>+6,72</td><td>+222,94</td></tr>
<tr><td>CM kênh B</td><td>+9,49</td><td>+233,20</td></tr>
<tr><td>E<sub>avg</sub> (cao hơn là tốt)</td><td>+0,84</td><td>+3,23</td></tr>
<tr><td>E<sub>linF,avg</sub> (thấp hơn là tốt)</td><td>−0,55</td><td>−5,41</td></tr>
</tbody></table></div>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h7.webp" width="1600" height="791" loading="lazy" alt="Hình 7: ảnh I02 của TID2013 và ảnh kết quả của các phương pháp so sánh"><figcaption>Hình 7. Ảnh I02 (TID2013, tối và tương phản thấp) và kết quả của ESIHE, RICE, GHMF, ROHIM, Hint-FC<sub>fz</sub>. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h8.webp" width="1600" height="860" loading="lazy" alt="Hình 8: ảnh I10 của TID2013 và ảnh kết quả của các phương pháp so sánh"><figcaption>Hình 8. Ảnh I10 (TID2013) và kết quả của các phương pháp. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/ice-hint-h9.webp" width="1600" height="1424" loading="lazy" alt="Hình 9: ảnh I24 của TID2013 và ảnh kết quả của các phương pháp so sánh"><figcaption>Hình 9. Ảnh I24 (TID2013) và kết quả của các phương pháp. Ngo, Nguyen, Nguyen (2019), © Elsevier B.V.</figcaption></figure>
<h4>Các bài bổ sung</h4>
<ul>
<li><strong><a href="#cb-mot-phuong-phap-moi-de-nang">Tạp chí CNTT&amp;TT, 06/2017</a></strong> (Nguyễn Văn Quyền, Trần Thái Sơn, Nguyễn Tân Ân, Ngô Hoàng Huy, Đặng Duy An). Đặt nền cho bước 1 của Hint-FC<sub>fz</sub>: phân cụm mờ FCM cả tổ hợp kênh, lược đồ xám mờ theo từng cụm và nhiều dải động mức xám để dựng phép biến đổi kênh ảnh bảo toàn thứ tự.</li>
<li><strong><a href="#cb-xay-dung-do-do-thuan-nhat">Tạp chí CNTT&amp;TT, 12/2017</a></strong> (Nguyễn Văn Quyền, Ngô Hoàng Huy, Nguyễn Cát Hồ, Trần Thái Sơn). Tìm phép gộp tốt hơn cho độ thuần nhất, tiền đề của độ đo HO<sub>MP</sub>.</li>
<li><strong><a href="#cb-ve-mot-he-luat-ngon-ngu">Tạp chí Khoa học ĐH Hải Phòng, 01/2020</a></strong> (Nguyễn Văn Quyền). Mở rộng hệ 5 luật của Hint thành hệ 7 luật với hai gia tử very và little; Mệnh đề 3.1 chứng minh Hint của bài này thỏa luôn hai luật mới khi β<sub>Y</sub> ≥ 0,7 (có thể nới đến 0,6321), và thực nghiệm cho kết quả tương đương. Nghĩa là hệ 5 luật một gia tử đã đủ.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<ul>
<li>Thử hệ luật phức tạp hơn năm luật và nhiều gia tử hơn.</li>
<li>Đánh giá ảnh hưởng của phương pháp nội suy và giá trị tham số mờ tới chất lượng bộ tăng tương phản.</li>
</ul>
<p class="gt-nguon">Hình trong mục này lấy từ bài báo đã xuất bản: H.H. Ngo, C.H. Nguyen, V.Q. Nguyen, Applied Soft Computing 76 (2019) 744–762, <a href="https://doi.org/10.1016/j.asoc.2018.12.034" target="_blank" rel="noopener">doi:10.1016/j.asoc.2018.12.034</a>. Ảnh thử I01–I24 thuộc bộ dữ liệu TID2013.</p>
''',
    'Multi-view Image Dissimilarity': '''
<p class="gt-ht">Gửi <a href="https://sciconf.co/" target="_blank" rel="noopener">9th International Conference on Smart Computing and Informatics (SCI-2027)</a>, 26–27/4/2027, Swinburne Innovation Space, Hà Nội; kỷ yếu dự kiến trong Springer Lecture Notes in Networks and Systems. Bài đang phản biện, chưa có thư chấp nhận.</p>
<h4>Bài toán</h4>
<p>Tìm ảnh giống ảnh truy vấn trong một kho ảnh chuyên ngành (da liễu, X-quang) khi chỉ dùng các mạng học sâu đã huấn luyện sẵn, không tinh chỉnh. Mỗi mạng cho một "khung nhìn" đặc trưng với số chiều và thang khoảng cách khác nhau, nên cần một cách ghép có kiểm soát. Ngoài khoảng cách trực tiếp, hai ảnh còn có thể giống nhau vì chung nhiều ảnh lân cận.</p>
<h4>Ba đóng góp</h4>
<ul>
<li><strong>TOPSIS mốc cố định.</strong> Chi phí từng khung nhìn được hiệu chỉnh về [0, 1] trên kho ảnh, điểm lý tưởng 0 và phản lý tưởng 1 cố định, nên độ đo không phụ thuộc danh sách ứng viên (tránh đảo hạng của TOPSIS thông thường). Trọng số khung nhìn chọn bằng kiểm định trong, không dùng dữ liệu kiểm thử.</li>
<li><strong>NA-TOPSIS.</strong> Độ chồng lấp Jaccard giữa k ảnh gần nhất của hai ảnh được đưa vào như một tiêu chí nữa trong cùng hình học TOPSIS, với trọng số λ. Bài báo chứng minh độ đo nằm trong [0, 1], đơn điệu theo từng chi phí, λ = 0 cho lại TOPSIS và λ = 1 cho Jaccard thuần.</li>
<li><strong>Thực nghiệm có kiểm soát.</strong> So sánh khoảng cách thô, chuẩn hóa, trọng số khung nhìn và độ mạnh lân cận, gồm cả khung nhìn văn bản triệu chứng.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-na-topsis-quy-trinh.webp" width="1800" height="560" loading="lazy" alt="Minh họa quy trình NA-TOPSIS sáu bước: nhiều khung nhìn, chi phí từng khung, TOPSIS mốc cố định, Jaccard lân cận, NA-TOPSIS, danh sách kết quả"></figure>
<h4>Thực nghiệm</h4>
<p>Năm phần gộp lại (five-fold) trên ba bộ dữ liệu, bốn khung nhìn ResNet-50, EfficientNet-B7, ViT, DINOv2 đã chuẩn hóa 3σ-opt: DermNet (5.888 ảnh, 23 nhóm bệnh), ROCOv2 (69.884 ảnh X-quang gắn khái niệm UMLS) và SCIN (5.659 ảnh da do cộng đồng đóng góp, 204 nhãn đại diện). Trên SCIN còn thử thêm khung nhìn ảnh và văn bản triệu chứng từ BiomedCLIP.</p>
<div class="gt-bang"><table><thead><tr><th>mAP@10, khoảng cách cosine (%)</th><th>DermNet</th><th>ROCOv2</th></tr></thead><tbody>
<tr><td>DINOv2 (khung nhìn tốt nhất)</td><td>17,45</td><td>23,88</td></tr>
<tr class="gt-noi"><td>W-TOPSIS (trọng số chọn qua kiểm định)</td><td>19,60</td><td>24,45</td></tr>
<tr><td>W-NA-TOPSIS (λ = 0,25)</td><td>18,31</td><td>24,13</td></tr>
</tbody></table></div>
<ul>
<li><strong>Truy hồi sớm.</strong> Ghép có trọng số vượt mọi khung nhìn đơn lẻ trên DermNet và vượt DINOv2 ở cả năm phần trên ROCOv2, với cả khoảng cách Euclid lẫn cosine.</li>
<li><strong>Truy hồi sâu.</strong> Thêm lân cận thường nâng mAP toàn kho và MAP@R (ROCOv2, cosine: mAP 16,83% so với 16,58%) nhưng có thể làm giảm mAP@10. Vai trò của lân cận phụ thuộc độ sâu danh sách.</li>
<li><strong>SCIN.</strong> Thêm khung nhìn ảnh hoặc văn bản BiomedCLIP đều nâng mAP@10 tốt nhất (khoảng cách Euclid: 6,10% với bốn khung nhìn, 6,64% khi thêm ảnh, 6,79% khi thêm văn bản). Trọng số học được không phải lúc nào cũng hơn trọng số đều.</li>
<li>Các mức cải thiện nhỏ; với năm phần, kiểm định Wilcoxon không đạt ý nghĩa thống kê sau hiệu chỉnh Holm. Bài báo trình bày kết quả như khám phá.</li>
</ul>
''',
    'Intuitionistic Fuzzy Preference Representations': '''
<p class="gt-ht">Gửi <a href="https://sciconf.co/" target="_blank" rel="noopener">9th International Conference on Smart Computing and Informatics (SCI-2027)</a>, 26–27/4/2027, Swinburne Innovation Space, Hà Nội; kỷ yếu dự kiến trong Springer Lecture Notes in Networks and Systems. Bài đang phản biện, chưa có thư chấp nhận.</p>
<h4>Bài toán</h4>
<p>Tìm các cộng đồng người dùng cùng sở thích khi chỉ có (người dùng, sản phẩm, điểm đánh giá) và dữ liệu rất thưa, không có nhãn nhóm. Đây là bước đứng trước hệ gợi ý nhóm: thay vì lấy nhóm ngẫu nhiên, ta muốn các nhóm thật sự hợp nhau. Phương pháp GDPCP tóm mỗi cặp (người dùng, cụm sản phẩm ẩn) bằng một điểm vô hướng, nên bỏ mất bốn thông tin:</p>
<ul>
<li><strong>Độ tin cậy.</strong> Cùng một điểm có thể dựa trên 20 hay chỉ 2 đánh giá.</li>
<li><strong>Độ phân tán.</strong> Đánh giá quanh 3 và đánh giá 5 với 1 có cùng trung bình 3 nhưng khác hẳn nhau.</li>
<li><strong>Mức hoạt động.</strong> Điểm tổng tăng theo số lượt đánh giá chứ không theo mức thích.</li>
<li><strong>Thiếu dữ liệu.</strong> Cụm chưa đánh giá nhận điểm 0, không phân biệt được "chưa biết" với "không thích".</li>
</ul>
<h4>Đóng góp</h4>
<ul>
<li><strong>Đóng góp chính: IFN-G-AW.</strong> Mỗi sở thích là một số mờ trực cảm Gauss dạng hàm: tâm là điểm trung bình có trọng số đã chuẩn hóa; độ rộng của hàm thuộc và hàm không thuộc tăng theo độ phân tán và giảm khi số mẫu hiệu dụng lớn. Bài báo chứng minh biểu diễn hợp lệ (μ, ν, π không âm, tổng bằng 1). Cụm chưa có đánh giá nhận hồ sơ trống (0, 0, 1). Chỉ thay bước biểu diễn sở thích, các nhân tố NMF dùng chung với GDPCP.</li>
<li><strong>Đóng góp phụ: giao thức đánh giá không cần nhãn.</strong> So mức đồng thuận đánh giá trên dữ liệu giữ lại giữa các cặp trong cùng cộng đồng và khác cộng đồng (theo hướng và theo giá trị tuyệt đối), cho chín biểu diễn trên cùng phân chia dữ liệu.</li>
<li><strong>Áp dụng phương pháp mới.</strong> Phiên bản cầu, tự cài đặt, của bộ tối ưu e-means (2026) để tăng tốc phân cụm đặc trưng nhiều chiều.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-ifn-g-so-sanh.webp" width="1800" height="640" loading="lazy" alt="Minh họa: với GDPCP hai người dùng có cùng điểm 0,75 trùng nhau; với số mờ trực cảm Gauss, hàm thuộc hẹp và rộng cùng tâm 0,75 cách nhau 0,566"></figure>
<h4>Thực nghiệm thí điểm</h4>
<p>MovieLens 100K (943 người dùng, 1.682 phim, 100.000 đánh giá; ba lần chia) và FilmTrust (1.508 người dùng, 2.071 phim, 35.494 đánh giá; một lần chia, không dùng mạng tin cậy). Hạng NMF 20, 20 cộng đồng, phân cụm K-means cầu. Chỉ số là hiệu đồng thuận trong trừ ngoài cộng đồng; càng lớn càng tách tốt.</p>
<div class="gt-bang"><table><thead><tr><th>Hiệu đồng thuận trong − ngoài</th><th>ML cosine</th><th>ML tuyệt đối</th><th>FT cosine</th><th>FT tuyệt đối</th></tr></thead><tbody>
<tr><td>GDPCP-S</td><td>0,000382</td><td>0,005059</td><td>0,003053</td><td>0,009599</td></tr>
<tr><td>IFN-S (vô hướng)</td><td>0,005271</td><td>0,036380</td><td>0,013709</td><td>0,074606</td></tr>
<tr class="gt-noi"><td>IFN-G-AW (đề xuất)</td><td>0,006199</td><td>0,041589</td><td>0,008023</td><td>0,068505</td></tr>
</tbody></table></div>
<ul>
<li><strong>So với GDPCP.</strong> IFN-G-AW cho hiệu lớn hơn ở cả bốn lần chia đã chạy xong, trên cả hai chỉ số.</li>
<li><strong>So với biểu diễn mờ vô hướng.</strong> Kết quả không nhất quán: IFN-G-AW hơn trên MovieLens nhưng thua IFN-S trên FilmTrust. Độ do dự (hesitation) không phải lúc nào cũng giúp ích.</li>
<li><strong>Tốc độ.</strong> Bản cầu của e-means nhanh hơn 1,43–2,49 lần (IFN-G-AW trên MovieLens: 1,915 giây còn 1,044 giây) nhưng làm giảm độ tách của đặc trưng đề xuất, nên K-means cầu vẫn là thuật toán chính.</li>
<li>Số lần chia ít nên bài báo không khẳng định ý nghĩa thống kê.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<ul>
<li>Cộng đồng tìm được có thể thay nhóm ngẫu nhiên trong khung gợi ý nhóm GEAS–Choquet của nhóm; hiệu quả với chất lượng gợi ý nhóm cần đánh giá riêng.</li>
</ul>
''',
    'Consensus-Driven Group Recommendation': '''
<h4>Bài toán</h4>
<p>Hệ gợi ý nhóm phải dự đoán đúng sở thích của từng thành viên rồi gộp các ý kiến khác nhau, có khi xung đột, thành một danh sách chung công bằng. Bài toán khó nhất khi dữ liệu chỉ có bộ ba (người dùng, sản phẩm, điểm đánh giá), rất thưa, không có nhân khẩu học, thông tin sản phẩm, quan hệ xã hội hay nhóm định sẵn, và nhóm được hình thành tùy lúc. Bài báo xếp bài toán này vào nhánh <em>gợi ý nhóm trên phản hồi tường minh thưa</em>, một trong bốn nhánh của hệ gợi ý nhóm (giàu ngữ cảnh, lai siêu dữ liệu, tường minh thưa, phản hồi ẩn).</p>
<h4>Bốn đóng góp</h4>
<ul>
<li><strong>Khung GEASF hướng đồng thuận.</strong> Kết hợp lọc cộng tác, bổ sung ứng viên và tổng hợp mờ trong một quy trình thống nhất cho dữ liệu tường minh thưa.</li>
<li><strong>Độ đo GEAS (đóng góp chính).</strong> Kết hợp thành phần hình học nắm cấu trúc mẫu đánh giá (TAJ) với thành phần có tính đến bất định, đo độ tin cậy của bằng chứng khi hai người chỉ chấm chung vài sản phẩm (UASimJ). Thành phần nào trội được chọn theo độ tin cậy của cả bộ dữ liệu; thành phần còn lại chỉ bù vào khi độ tương đồng trội thấp hơn ngưỡng τ.</li>
<li><strong>Ứng viên Borda và tổng hợp Choquet.</strong> Hợp danh sách Top-N của từng thành viên, bổ sung ứng viên theo Borda Count để xếp hạng phân biệt hơn, rồi tổng hợp bằng tích phân Choquet với độ đo mờ phản ánh mức ảnh hưởng khác nhau của thành viên.</li>
<li><strong>Độ mới theo mạng tin cậy.</strong> Hai chỉ số mới NTC (độ hiếm của sản phẩm trong mạng tin cậy) và NTR (mức khác biệt đánh giá giữa những người tin nhau), bổ sung cho độ mới cổ điển.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-geasf-quy-trinh.webp" width="1800" height="560" loading="lazy" alt="Minh họa khung GEASF sáu bước: dữ liệu, độ đo GEAS, lân cận và dự đoán, tập ứng viên, tổng hợp nhóm bằng Choquet, gợi ý cho nhóm"></figure>
<figure class="minh-hoa gt-hinh gt-hinh--hep"><img src="assets/img/geas-be-mat.webp" width="566" height="538" loading="lazy" alt="Bề mặt GEAS theo thành phần trội S1 và thành phần bù S2: GEAS bằng S1 khi S1 lớn hơn hoặc bằng ngưỡng tau, bằng alpha S1 cộng (1 trừ alpha) min(S2, tau) khi S1 nhỏ hơn tau"><figcaption>Bề mặt GEAS: khi độ tương đồng trội S<sub>1</sub> ≥ τ thì GEAS = S<sub>1</sub>; khi S<sub>1</sub> &lt; τ thì GEAS = αS<sub>1</sub> + (1 − α)·min{S<sub>2</sub>, τ}.</figcaption></figure>
<h4>Thực nghiệm</h4>
<p>MovieLens100K (943 người dùng, 1.682 phim, 100.000 đánh giá, độ thưa 93,7%) và FilmTrust (1.508 người dùng, 2.071 phim, 35.497 đánh giá, có mạng tin cậy nhưng GEAS không dùng đến). Trên MovieLens100K, thành phần bằng chứng UASimJ được chọn làm thành phần trội; trên FilmTrust, thành phần hình học TAJ được chọn.</p>
<div class="gt-bang"><table><thead><tr><th>Dự đoán cá nhân, MovieLens100K (lân cận TOPSIS)</th><th>RMSE</th><th>MAE</th></tr></thead><tbody>
<tr><td>Cosine</td><td>1,1172</td><td>0,8705</td></tr>
<tr><td>TAJ</td><td>1,0582</td><td>0,8058</td></tr>
<tr><td>UASim</td><td>1,1051</td><td>0,8537</td></tr>
<tr><td>UASimJ</td><td>1,0577</td><td>0,8059</td></tr>
<tr class="gt-noi"><td>GEAS</td><td>1,0575</td><td>0,8057</td></tr>
</tbody></table></div>
<div class="gt-bang"><table><thead><tr><th>Gợi ý nhóm, MovieLens100K, Top-10</th><th>Hài lòng cộng</th><th>RMSE-G</th><th>MAE-G</th><th>Công bằng 1</th><th>Công bằng 2</th></tr></thead><tbody>
<tr><td>Phương pháp Choquet trước đó</td><td>4,2957</td><td>0,7804</td><td>0,5285</td><td>0,9027</td><td>0,9045</td></tr>
<tr class="gt-noi"><td>GEASF</td><td>4,3402</td><td>0,7426</td><td>0,5043</td><td>0,9205</td><td>0,9128</td></tr>
</tbody></table></div>
<ul>
<li><strong>Dự đoán cá nhân.</strong> GEAS cho sai số thấp nhất trong các độ đo lân cận được so sánh; sai số tương đương thuật toán NNM (RMSE 1,0149) nhưng nhanh hơn khoảng 8,5 lần (424 so với 3.615 giây) và tốn ít bộ nhớ hơn rất nhiều.</li>
<li><strong>Gợi ý nhóm.</strong> Trên MovieLens100K, GEASF tăng mức hài lòng và cả hai chỉ số công bằng, đồng thời giảm sai số nhóm so với phương pháp tổng hợp Choquet trước đó, ở mọi độ dài danh sách từ Top-5 đến Top-40 và mọi cấu hình được thử.</li>
<li><strong>So với học sâu (NeuMF) trên FilmTrust.</strong> GEASF đạt mức hài lòng và công bằng 1 cao hơn, độ mới thấp hơn (gợi ý quen thuộc hơn); NeuMF có sai số nhóm thấp hơn và công bằng 2 cao hơn một chút. Dự đoán cá nhân chính xác hơn chưa chắc cho gợi ý nhóm đồng thuận hơn.</li>
<li><strong>Vì sao phải đánh giá gián tiếp.</strong> Với nhóm hình thành ngẫu nhiên trên dữ liệu thưa, sản phẩm mà mọi thành viên đều đã chấm gần như không có: trên MovieLens100K, cận xác suất có ít nhất một sản phẩm chung chỉ khoảng 0,42; 0,027 và 0,0017 với nhóm 3, 4 và 5 người. Vì vậy đồng thuận được đánh giá qua các chỉ số tính trên điểm dự đoán, kèm cận xác suất liên hệ với đồng thuận thực.</li>
</ul>
<h4>Giới hạn</h4>
<ul>
<li>Các chỉ số hài lòng, công bằng, độ mới là chỉ báo tính trên điểm dự đoán, không phải đo trực tiếp đồng thuận thực; muốn đo trực tiếp cần dữ liệu đánh giá cấp nhóm hoặc khảo sát người dùng.</li>
<li>Độ đo mờ dùng lại công thức đã công bố, chưa học từ dữ liệu.</li>
<li>Bằng chứng chấm chung thưa và chi phí tính lân cận vẫn là giới hạn.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<p>Học độ đo mờ riêng cho từng người dùng và kết hợp bộ dự đoán học sâu với GEAS để cân bằng độ chính xác cá nhân với đồng thuận của nhóm.</p>
''',
    'Learning Linear Fusion Weights': '''
<h4>Bài toán</h4>
<p>Các bộ trích đặc trưng đã huấn luyện sẵn như ResNet-50, EfficientNet-B7, ViT-B/16, DINOv2 cho phép truy vấn ảnh theo nội dung mà không cần huấn luyện lại mạng, nhưng mỗi đặc trưng khác nhau về số chiều, thang khoảng cách và độ tin cậy khi xếp hạng. Phần lớn phương pháp học độ đo lại cần nhãn lớp hoặc rất nhiều tham số. Câu hỏi đặt ra: làm sao so sánh và kết hợp các đặc trưng cho đúng với khái niệm "liên quan" của bài toán, chỉ bằng thông tin liên quan tương đối (ảnh A gần truy vấn hơn ảnh B)?</p>
<h4>Vì sao chỉ hợp nhất là chưa đủ</h4>
<p>Nếu cả bốn đặc trưng cùng xếp sai một bộ ba (đặt ảnh không liên quan gần truy vấn hơn ảnh liên quan), thì không cách hợp nhất đơn điệu nào sửa được lỗi đó. Bài báo gọi tỉ lệ các bộ ba như vậy là <em>sàn lỗi nội tại</em>. Muốn hạ sàn lỗi, phải thay đổi hình học bên trong từng đặc trưng trước khi hợp nhất.</p>
<h4>Ba đóng góp</h4>
<ul>
<li><strong>Thích nghi hình học có xét sàn lỗi (GAL).</strong> Mỗi đặc trưng được học một phép biến đổi có cấu trúc, khởi tạo bằng phân tích thành phần lân cận (NCA) rồi tinh chỉnh bằng lề bộ ba, nhằm giảm số bộ ba mà mọi đặc trưng cùng xếp sai.</li>
<li><strong>Hối tiếc lề so với oracle (OMR).</strong> Học một trọng số cho mỗi đặc trưng bằng cách cực tiểu bình phương hối tiếc lề; bài toán lồi, có cận sai số xếp hạng và bảo đảm hội tụ khi lề cố định.</li>
<li><strong>Biểu diễn Mahalanobis có cấu trúc khối.</strong> Với hiệu chỉnh affine dương của các độ khác biệt dạng toàn phương, điểm hợp nhất có dạng Mahalanobis khối và giữ đúng thứ tự truy xuất trên một chỉ mục vector duy nhất.</li>
</ul>
<h4>Thực nghiệm</h4>
<p>Ba bộ ảnh y tế với ba kiểu liên quan: DermNet (5.888 ảnh, 23 bệnh, một nhãn mỗi ảnh), ROCOv2 (79.788 ảnh X-quang, CT, MRI…, liên quan theo độ trùng khái niệm UMLS) và SCIN (ảnh da tự chụp, nhãn từ chẩn đoán phân biệt, nhiều nhiễu). Kiểm định chéo 5 phần; so sánh với Smooth-AP (SAP), Recall@k (RS@k), NCA, CMML, ISMLP và hai tham chiếu dùng nhãn lớp Softmax, ArcFace.</p>
<div class="gt-bang"><table><thead><tr><th>mAP@10</th><th>DermNet</th><th>ROCOv2</th><th>SCIN</th></tr></thead><tbody>
<tr><td>SAP</td><td>0,194</td><td>0,240</td><td>0,060</td></tr>
<tr><td>RS@k</td><td>0,176</td><td>0,235</td><td>0,058</td></tr>
<tr><td>NCA (liên quan)</td><td>0,215</td><td>0,236</td><td>0,066</td></tr>
<tr><td>CMML</td><td>0,185</td><td>0,237</td><td>0,061</td></tr>
<tr><td>ISMLP</td><td>0,184</td><td>0,237</td><td>0,059</td></tr>
<tr><td>ArcFace</td><td>0,206</td><td>0,249</td><td>0,076</td></tr>
<tr class="gt-noi"><td>GAL–OMR</td><td>0,348</td><td>0,265</td><td>0,103</td></tr>
</tbody></table></div>
<figure class="minh-hoa gt-hinh"><img src="assets/img/gal-omr-map10.webp" width="1382" height="634" loading="lazy" alt="Biểu đồ mAP@10 của các phương pháp trên DermNet, ROCOv2 và SCIN; GAL–OMR cao nhất ở cả ba bộ"></figure>
<ul>
<li><strong>Cao nhất ở mọi chỉ số chính.</strong> GAL–OMR đạt giá trị trung bình cao nhất ở cả 15 cặp bộ dữ liệu – chỉ số (Hit@1, mAP@10, MAP@R, mAP, Recall@K), kể cả trên đúng tiêu chí mà từng đối thủ tối ưu: hơn NCA về Hit@1, hơn SAP về mAP@10, hơn RS@k về Recall@K (kiểm định Wilcoxon, p &lt; 0,001).</li>
<li><strong>DermNet.</strong> mAP@10 tăng từ 0,194 (SAP) lên 0,348; MAP@R đạt 0,170 so với 0,077 của NCA. Độ chính xác nhận dạng top-1 qua truy xuất đạt 0,477, so với 0,399 của ArcFace.</li>
<li><strong>Nguồn của mức tăng.</strong> Thử bỏ từng thành phần cho thấy mức tăng chủ yếu đến từ hình học học được trong từng đặc trưng. GAL hạ sàn lỗi nội tại từ 0,141 xuống 0,030 trên DermNet, từ 0,095 xuống 0,045 trên ROCOv2 và từ 0,081 xuống 0,046 trên SCIN.</li>
<li><strong>Nhãn nhiễu.</strong> Trên SCIN, mọi phương pháp chỉ còn khoảng 30% mAP@10 so với DermNet, nhưng thứ tự giữ nguyên và GAL–OMR vẫn hơn NCA cùng số tham số khoảng 1,36 lần.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/gal-omr-san-loi.webp" width="1172" height="538" loading="lazy" alt="Sàn lỗi nội tại và hối tiếc bình phương trước và sau khi học hình học trong từng đặc trưng trên DermNet, ROCOv2, SCIN"></figure>
<h4>Giới hạn</h4>
<ul>
<li>Các cận lý thuyết có điều kiện và có thể lỏng; bảo đảm lồi và hội tụ chỉ áp dụng cho OMR thuần, không cho toàn bộ mô hình GAL–OMR.</li>
<li>Đánh giá trong tập đóng; khả năng tổng quát sang lớp hoặc khái niệm mới chưa được kiểm chứng.</li>
<li>GAL–OMR tốn thời gian học hơn các phương pháp gọn như SAP, RS@k; NCA và các tham chiếu dùng nhãn lớp vẫn gọn hơn và nhanh hơn khi truy vấn.</li>
<li>Biểu diễn chính xác trên một chỉ mục không bảo đảm chỉ mục gần đúng trả đúng kết quả: HNSW giữ được hơn 98% Top-10 của GAL–OMR nhưng chỉ khoảng 88% với OMR trên ROCOv2.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<p>Nghiên cứu cơ chế hợp nhất tổng quát hơn, tổng quát hóa sang tập mở, đánh giá liên quan độc lập và thích nghi khi giám sát ít hoặc không hoàn hảo; kết hợp với bài báo đồng hành về tìm Top-K có chứng nhận (AMQB) để tăng tốc truy xuất có bảo đảm.</p>
''',
    'Certified Top-K Search': '''
<h4>Bài toán</h4>
<p>Khi mỗi ảnh được mô tả bằng nhiều đặc trưng (ResNet-50, EfficientNet-B7, ViT-B/16, DINOv2), cách hợp nhất đơn giản và hiệu quả là lấy tổng có trọng số của các khoảng cách Mahalanobis trên từng đặc trưng. Mỗi số hạng là khoảng cách <em>không bình phương</em>, nên điểm hợp nhất không phải dạng toàn phương và các chỉ mục vector (FAISS, Milvus) vốn chỉ tính tích trong hay bình phương khoảng cách không tìm trực tiếp được. Thực tế người ta phải quét toàn bộ kho ảnh, hoặc tìm gần đúng rồi xếp hạng lại mà không có bảo đảm nào về kết quả.</p>
<h4>Ý tưởng chính</h4>
<p>Trên một khoảng giới hạn, khoảng cách luôn xấp xỉ đều được bằng một hàm affine của bình phương của nó, mà bình phương khoảng cách lại đúng là thứ chỉ mục vector tính. Xấp xỉ minimax với cách phủ tối ưu biến khoảng cách hợp nhất thành bao dưới của các dạng Mahalanobis dịch chuyển, và mọi dạng này cùng được chấm điểm bằng một vector nâng chung cho mỗi ảnh.</p>
<h4>Bốn đóng góp</h4>
<ul>
<li><strong>Xấp xỉ minimax tối ưu.</strong> Xấp xỉ khoảng cách bằng hàm affine của bình phương, kèm cách phủ tối ưu cho sai số cho trước và số mảnh tiệm cận chính xác.</li>
<li><strong>Một chỉ mục chung.</strong> Một chỉ mục kích thước p + T dùng cho mọi nhánh và mọi bộ trọng số không âm, có kết quả về bảo toàn thứ hạng và bán kính được chứng nhận.</li>
<li><strong>Thuật toán AMQB.</strong> Vài lần dò chặn miền giá trị của từng đặc trưng; một dây cung một phía trên miền đó cho một cận dưới toàn phương mà không ứng viên chưa xét nào vi phạm được; một lần tìm theo vùng chính xác rồi kiểm tra lại trả về đúng Top-K với nhiều nhất h + 2 ≤ T + 2 lần tìm, không phụ thuộc độ chính xác của xấp xỉ.</li>
<li><strong>Định lý tổng quát.</strong> Cách dựng đúng cho mọi phép biến đổi lõm, không giảm theo bình phương khoảng cách: khoảng cách lũy thừa, hàm mất mát bền vững (Charbonnier, Cauchy), khoảng cách nhân Gauss, khoảng cách trắc địa trên mặt cầu và khoảng cách log-Euclid giữa các ma trận đối xứng xác định dương.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/amqb-quy-trinh.webp" width="1600" height="524" loading="lazy" alt="Sơ đồ các bước của AMQB: chỉ mục dựng sẵn, tìm hạt giống Top-K, dò từng đặc trưng, đặt ngưỡng, thu hẹp khoảng, tìm theo vùng, kiểm tra lại"></figure>
<h4>Thực nghiệm</h4>
<p>Sáu bộ mô phỏng có phân bố kiểm soát được: S1 giống DermNet (5.589 ảnh, 23 lớp), S2 giống ROCOv2 (15.000 ảnh, nhiều khái niệm mỗi ảnh), S3 giống SCIN (8.000 ảnh, 35% nhãn nhiễu), S4 đến S6 kiểm tra quy mô (tới 100.000 ảnh, 10 đặc trưng), trùng lặp và đặc trưng trên đa tạp. Kiểm định chéo 5 phần, K = 10, một chỉ mục FAISS IndexFlatIP, so với 9 phương pháp đối chứng.</p>
<div class="gt-bang"><table><thead><tr><th>Phương pháp (S1 / S2 / S3)</th><th>Đúng Top-10</th><th>Số ảnh phải tính</th><th>Thời gian so với quét toàn bộ</th></tr></thead><tbody>
<tr><td>Quét toàn bộ</td><td>100%</td><td>4.471 / 12.000 / 6.400</td><td>1,00</td></tr>
<tr class="gt-noi"><td>AMQB-E</td><td>100%</td><td>106 / 95 / 99</td><td>0,72 / 0,53 / 0,60</td></tr>
<tr><td>Tìm có chứng nhận một chỉ mục</td><td>100%</td><td>toàn bộ</td><td>1,43 / 1,35 / 1,41</td></tr>
<tr><td>Threshold Algorithm</td><td>100%</td><td>1.037 / 968 / 788</td><td>1,21 / 0,45 / 0,63</td></tr>
<tr><td>Cây VP</td><td>100%</td><td>4.466 / 11.212 / 6.291</td><td>3,02 / 2,14 / 3,21</td></tr>
<tr><td>HNSW + xếp hạng lại</td><td>recall 0,989–0,996</td><td>50</td><td>0,05–0,12</td></tr>
<tr><td>IVF + xếp hạng lại</td><td>recall 0,642–0,799</td><td>50</td><td>0,02–0,06</td></tr>
</tbody></table></div>
<ul>
<li><strong>Đúng trên mọi truy vấn.</strong> AMQB trả về đúng Top-10 tham chiếu ở mọi truy vấn của mọi phần dữ liệu, không lần nào quá 6 lần tìm, và chỉ phải tính 0,8–2,4% kho ảnh.</li>
<li><strong>Nhanh hơn các phương pháp chính xác.</strong> Tính theo trung vị, AMQB-E nhanh hơn quét toàn bộ 1,44–1,90 lần, hơn tìm có chứng nhận một chỉ mục 2,05–2,56 lần và hơn cây VP 3,64–5,33 lần. Các chỉ mục gần đúng như HNSW nhanh hơn nhưng không chứng nhận được danh sách trả về.</li>
<li><strong>Chọn khoảng cách theo chất lượng.</strong> Tổng Mahalanobis cho mAP@10 cao hơn ghép nối vector (cách duy nhất một chỉ mục phục vụ được nếu không có AMQB) trên cả S1–S3; khoảng cách trắc địa trên mặt cầu cho mức tăng lớn nhất.</li>
<li><strong>DermNet.</strong> Với 4.471 ảnh và 100 truy vấn, AMQB-E trùng Top-10 của quét toàn bộ ở mọi truy vấn, chỉ tính 1,50% kho ảnh với trung bình 5,94 lần tìm, và giảm độ trễ trung bình 28,1%.</li>
<li><strong>Không phải sửa hạ tầng.</strong> Trên Milvus, AMQB trả về cùng danh sách có thứ tự như trên FAISS ở mọi truy vấn được đối chiếu.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/amqb-dermnet.webp" width="1600" height="508" loading="lazy" alt="Kết quả tìm ảnh da liễu DermNet bằng AMQB"></figure>
<h4>Giới hạn</h4>
<ul>
<li>AMQB chỉ nhanh hơn quét toàn bộ khi số đặc trưng ít (tới khoảng tám) hoặc kho ảnh lớn; trên S4, hệ số tăng tốc giảm từ 1,90 khi có 2 đặc trưng xuống 0,85 khi có 10.</li>
<li>Bảo đảm cần chỉ mục phẳng; chứng nhận việc cắt tỉa trên chỉ mục file đảo hay đồ thị còn là bài toán mở.</li>
<li>Kết quả kiểm định chéo 5 phần trên ba bộ ảnh y tế (DermNet, ROCOv2, SCIN) đang được hoàn thiện; phần DermNet hiện dùng một lần chia và 100 truy vấn.</li>
<li>Thời gian đo bằng Python đơn luồng: tỉ lệ trong cùng một bảng so được với nhau, giá trị tuyệt đối thì không.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<p>Mở rộng các cận sang chỉ mục riêng cho từng đặc trưng và chỉ mục gần đúng, và học trọng số hợp nhất cùng với bảo đảm truy xuất.</p>
''',
    'Hedge-algebra linguistic risk triage': '''
<h4>Bài toán</h4>
<p>Sàng lọc rủi ro tài chính gặp ba khó khăn cùng lúc. Sự kiện kiệt quệ rất hiếm, chỉ khoảng 0,4–7% số quan sát. Kết quả phải giải thích được cho người rà soát. Người ra quyết định thường chỉ nhận một mức rủi ro thô, không biết việc dựa vào mức đó có thể gây tổn thất bao nhiêu.</p>
<h4>Ba đóng góp</h4>
<ul>
<li><strong>Biểu diễn bằng đại số gia tử.</strong> Mỗi chỉ số tài chính được xếp hạng trong từng nước rồi mô tả bằng các từ có thứ tự như <em>Low</em>, <em>Very Low</em>, <em>Little High</em>. Điều kiện, kết luận và thông điệp gửi người ra quyết định dùng chung một hệ từ.</li>
<li><strong>Học luật dọc theo gia tử.</strong> Luật bắt đầu từ các từ tổng quát và chỉ nhận thêm gia tử khi dữ liệu ủng hộ. Bằng chứng của một từ bằng tổng bằng chứng của các từ con, nên hệ luật ngắn và không mâu thuẫn dù có ít sự kiện.</li>
<li><strong>Quyết định dựa trên từ.</strong> Từ chỉ rủi ro dẫn tới một trong ba hành động: <em>theo dõi</em>, <em>rà soát</em> hoặc <em>đánh giá chi tiết hơn</em>. Mỗi hành động kèm một chứng nhận minimax; ngân sách thông tin được dành cho nơi giảm cận tổn thất nhiều nhất.</li>
</ul>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-ha-bir-hai-lop.webp" width="1800" height="900" loading="lazy" alt="Minh họa: kiến trúc hai lớp của HA-BIR. Lớp 1 học luật ngôn ngữ từ báo cáo tài chính; lớp 2 ánh xạ điểm rủi ro 7,0% vào từ Possibly High (5,2–7,7%) nằm trên ngưỡng 5%, chọn hành động rà soát kèm chứng nhận minimax"></figure>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-ha-bir-hoc-luat.webp" width="1800" height="900" loading="lazy" alt="Minh họa: học luật dọc theo gia tử. Cây từ Low, Very Low, Little Low; bằng chứng của từ cha bằng tổng bằng chứng của từ con; năm bước học luật"></figure>
<h4>Một ví dụ</h4>
<p>Một doanh nghiệp Việt Nam có lợi nhuận trước thuế thấp, hàng tồn kho thấp và hệ số thanh toán hiện hành cao. Hệ thống ước lượng rủi ro 7,0%, tương ứng với từ <em>Possibly High</em> (5,2–7,7%). Với ngưỡng 5%, cả khoảng nằm trên ngưỡng: doanh nghiệp được đưa vào diện <em>rà soát</em> và cận tổn thất do dùng từ bằng 0. Về sau, doanh nghiệp này thực sự gặp sự kiện kiệt quệ.</p>
<h4>Dữ liệu</h4>
<div class="gt-bang"><table><thead><tr><th>Nền kinh tế</th><th>Quy mô</th></tr></thead><tbody>
<tr><td>Mỹ</td><td>78.682 quan sát, 8.971 doanh nghiệp, 1999–2018</td></tr>
<tr><td>Việt Nam</td><td>7.282 quan sát theo năm, 636 doanh nghiệp niêm yết HOSE/HNX</td></tr>
<tr><td>Brazil</td><td>32.005 báo cáo quý, 2011–2023</td></tr>
<tr><td>Ba Lan</td><td>5.910 quan sát</td></tr>
<tr><td>Đài Loan</td><td>6.819 quan sát, 1999–2009</td></tr>
<tr><td>Indonesia</td><td>437 doanh nghiệp niêm yết, 2013–2022</td></tr>
</tbody></table></div>
<h4>Kết quả chính</h4>
<p>So sánh dùng 30 lần chia dữ liệu; mọi đối thủ được giữ ở dạng gốc.</p>
<div class="gt-bang"><table><thead><tr><th>Phương pháp</th><th>AUC trung bình</th><th>Lợi ích ròng trên 1.000 doanh nghiệp</th></tr></thead><tbody>
<tr class="gt-noi"><td>HA-BIR</td><td>0,825</td><td>18,5</td></tr>
<tr><td>Các phương pháp dựa trên luật (Mamdani, type-2, ANFIS, cây quyết định, bộ phân lớp đại số gia tử đã công bố)</td><td>0,739–0,774</td><td>14,9–15,4</td></tr>
<tr><td>Hồi quy logistic</td><td>0,794</td><td>14,9</td></tr>
<tr><td>Random Forest</td><td>0,825</td><td>18,0</td></tr>
<tr><td>XGBoost</td><td>0,821</td><td>17,9</td></tr>
<tr><td>FT-Transformer</td><td>0,829</td><td>17,7</td></tr>
</tbody></table></div>
<figure class="minh-hoa gt-hinh"><img src="assets/img/mh-ha-bir-so-sanh.webp" width="1800" height="1040" loading="lazy" alt="Minh họa: so sánh HA-BIR với năm nhóm phương pháp (luật ngôn ngữ, không chắc chắn, hồi quy và cây tổ hợp, Task-DP, học sâu) theo biểu diễn đầu vào, đầu ra, khả năng đọc bằng lời, đơn vị quyết định và cận tổn thất"></figure>
<ul>
<li><strong>Độ chính xác.</strong> HA-BIR hơn các phương pháp dựa trên luật và hồi quy logistic. Chênh lệch AUC với Random Forest, XGBoost và FT-Transformer nằm trong khoảng không chắc chắn; ở một số nước, mô hình hộp đen tốt hơn.</li>
<li><strong>Chất lượng của từ.</strong> Cận tổn thất trung bình bằng khoảng 20% so với từ của hệ mờ Mamdani, và 46–59% so với hai phương pháp chia khoảng bằng tối ưu số.</li>
<li><strong>Độ gọn.</strong> Giai đoạn học trên từng chỉ số cần trung bình 11 luật, so với 46 ở thiết kế trước, với độ chính xác tương đương.</li>
<li><strong>Nước chưa có nhãn.</strong> Hệ luật chung đạt AUC 0,783 ở nước không tham gia học, chủ yếu nhờ xếp hạng trong từng nước; muốn ra quyết định vẫn cần biết tỷ lệ sự kiện.</li>
</ul>
<h4>Giới hạn</h4>
<ul>
<li>Phương pháp được phát triển trên chính sáu nguồn dữ liệu này và cần kiểm chứng trên dữ liệu hoàn toàn mới.</li>
<li>Một số nước có rất ít sự kiện; các luật cụ thể còn thay đổi giữa các lần chia dữ liệu.</li>
<li>Trong lớp học luật, gia tử chưa làm tăng AUC trung bình; vai trò rõ nhất của chúng là ở lớp quyết định.</li>
<li>Chứng nhận chỉ bao quát tổn thất do dùng từ, không bao quát sai số của mô hình rủi ro.</li>
<li>Các luật chưa được chuyên gia tài chính thẩm định.</li>
</ul>
<h4>Hướng tiếp theo</h4>
<p>Kiểm chứng trên dữ liệu mới theo giao thức định trước và lấy ý kiến chuyên gia. Một hướng khác là dùng mô hình ngôn ngữ lớn đọc thông tin ngoài báo cáo tài chính để bổ sung gia tử; thử nghiệm ban đầu cho tín hiệu tích cực nhưng chưa đủ để kết luận.</p>
''',
}

VIDEO_CONG_BO = {'Hedge-algebra linguistic risk triage': ('assets/video/ha-bir.mp4', 'assets/img/ha-bir-slide-bia.webp', 'Video giới thiệu HA-BIR (7 phút 27 giây): từ báo cáo tài chính của một doanh nghiệp ví dụ đến đại số gia tử, luật ngôn ngữ, định lý chứng nhận và kết quả.'),
                 'Towards Open-Set Dermatology': ('drive:1m-aNRbLWC-aVyf5duuEAp6E-rGqT4zlD', '', 'Video trình bày bài báo tại hội nghị CSA 2026.'),
                 'Certified Top-K Search': ('assets/video/amqb.mp4', 'assets/img/amqb-poster.webp', 'Video giới thiệu AMQB (21 giây): trả về đúng Top-K như quét toàn bộ, sai số mỗi khoảng cách không quá 1/[4m(m+1)], chạy trên một chỉ mục tích trong có sẵn (FAISS, Milvus), tối đa T + 2 lần tìm; hình lấy từ bản thảo.'),
                 'Learning Linear Fusion Weights': ('assets/video/gal-omr.mp4', 'assets/img/gal-omr-poster.webp', 'Video giới thiệu GAL–OMR (27 giây): bài toán đặc trưng đông cứng, hai lớp GAL và OMR, tìm kiếm bằng một chỉ mục vector, kết quả mAP@10 trên DermNet, ROCOv2, SCIN và ví dụ Top-5; hình lấy từ bản thảo.')}
TRANG_THAI_TEN = dict(TRANG_THAI)
# Ghi đè khi không suy ra được từ mô tả
TRANG_THAI_RIENG = {'Towards Open-Set Dermatology': 'chap-nhan', 'Jaccard-Integrated Collaborative': 'bao-cao'}


def trang_thai(it):
    year, typ, label, title, body = it[:5]
    if typ != 'cong-bo':
        return ''
    for k, v in TRANG_THAI_RIENG.items():
        if title.startswith(k):
            return v
    if 'Đang phản biện' in body:
        return 'phan-bien'
    if re.search(r'Bản thảo|preprint|arXiv', body):
        return 'ban-thao'
    if 'Đã báo cáo' in body or 'Best Paper' in body:
        return 'bao-cao'
    if 'Nhà xuất bản' in body or 'ISBN' in body:
        return 'sach'
    return 'xuat-ban'


def nhom_nam(year):
    y = int(year[:4])
    return str(y) if y >= 2024 else ('2019-2023' if y >= 2019 else 'truoc-2019')


NHOM_NAM = [('2026', '2026'), ('2025', '2025'), ('2024', '2024'), ('2019-2023', '2019–2023'), ('truoc-2019', 'Trước 2019')]


def chi_muc(it):
    return 'scie-scopus' if it[1] == 'cong-bo' and re.search(r'SCIE|Scopus', it[4]) else ''


# ---------- Làm nổi thuật ngữ trong nội dung khóa học ----------
# 1) Phần nhãn trước dấu hai chấm ở đầu mục ("Theo loại phản hồi: ...") được in đậm.
# 2) Thuật ngữ, tên phương pháp, bộ dữ liệu, chỉ số (chữ Latin có chữ hoa, số, ký hiệu) và các thuật ngữ tiếng Việt trong danh sách: in đậm màu xanh.
THUAT_NGU_VI = sorted({
    'phản hồi tường minh', 'phản hồi ẩn', 'lọc cộng tác', 'lọc theo nội dung', 'phân rã ma trận', 'độ đo tương đồng', 
    'độ thưa', 'dữ liệu thưa', 'ma trận đánh giá', 'khởi đầu lạnh', 'tập ứng viên', 'tổng hợp ý kiến', 'tổng hợp hồ sơ', 'tổng hợp kết quả',
    'độ đo mờ', 'tích phân Choquet', 'tích phân Sugeno', 'tích phân mờ', 'số mờ trực cảm', 'tập mờ trực cảm', 'số neutrosophic', 'tập mờ', 'logic mờ',
    'đại số gia tử', 'mạng tin cậy', 'mạng xã hội', 'đồ thị tri thức', 'mô hình chuỗi', 'mô hình thế giới', 'mô hình ngôn ngữ lớn',
    'hệ đa tác tử', 'hệ gợi ý nhóm', 'gợi ý nhóm', 'hệ gợi ý', 'gợi ý hai chiều', 'gợi ý theo phiên', 'gợi ý theo ngữ cảnh',
    'hệ số co', 'cửa sổ trượt', 'suy giảm theo thời gian', 'dấu thời gian', 'hiệu chỉnh sai lệch', 
    'công bằng', 'đồng thuận', 'mức hài lòng', 'độ mới', 'đa dạng', 'độ phủ', 'quyền riêng tư', 'học liên kết', 'thử bỏ từng thành phần',
    'kiểm định thống kê', 'học tăng cường', 'học sâu', 'học máy', 'mạng nơ-ron', 'mạng nơ-ron đồ thị', 'chỉ mục vector',
    'vector nhúng', 'không gian vector', 'truy vấn ảnh', 'xếp hạng đa tạp', 
    'minimax', 'chứng nhận', 'giải tích', 'đại số tuyến tính', 
    'ra quyết định đa tiêu chí', 'cận tổn thất', 'ngân sách thông tin', 'phản hồi tường minh thưa', 'đại số gia tử', 'gia tử', 'độ đo tính mờ', 'khoảng mờ', 'độ tương phản', 'độ sáng xung quanh', 'độ thuần nhất', 'phân cụm mờ', 'toán tử mờ hóa', 'hằng số khuếch đại', 'entropy mờ', 'luật ngôn ngữ', 'số mờ trực cảm', 'hàm thuộc', 'hàm không thuộc', 'độ do dự', 'số mẫu hiệu dụng', 'độ chồng lấp', 'khung nhìn', 'truy hồi sớm', 'truy hồi sâu', 'phản lý tưởng', 'điểm lý tưởng', 'độ đo tương đồng', 'thành phần hình học', 'thành phần bằng chứng', 'mức hài lòng', 'sai số nhóm', 'độ mới', 'dự đoán cá nhân', 'bất định', 'sàn lỗi nội tại', 'bộ ba', 'thông tin liên quan tương đối', 'nhãn lớp', 'phân tích thành phần lân cận', 'hối tiếc', 'truy vấn ảnh theo nội dung', 'tập đóng', 'tập mở', 'chỉ mục gần đúng', 'tích trong', 'xấp xỉ minimax', 'khoảng cách Mahalanobis', 'quét toàn bộ', 'tìm theo vùng', 'cận dưới', 'vector nâng', 'khoảng cách trắc địa', 'chỉ mục phẳng', 'kiểm định chéo', 'độ trễ', 'lợi nhuận trước thuế', 'hàng tồn kho', 'hệ số thanh toán hiện hành', 'gia tử', 'Random Forest', 'hệ mờ', 'chia khoảng bằng tối ưu số', 'tỷ lệ sự kiện', 'giao thức định trước', 'chứng nhận minimax', 'xếp hạng trong từng nước', 'sự kiện kiệt quệ', 'luật ngôn ngữ', 'bằng chứng', 'lợi ích ròng', 'hồi quy logistic', 'mô hình hộp đen', 'trị riêng', 'vector riêng', 'định thức', 'đạo hàm', 'tích phân', 'số phức', 'ánh xạ tuyến tính', 'độc lập tuyến tính', 'biến ngẫu nhiên', 'kỳ vọng', 'phương sai', 'hồi quy', 'tối ưu hóa', 'hàm mất mát', 'lan truyền ngược', 'quy nạp', 'đệ quy', 'suy luận xấp xỉ', 'hệ luật', 'cây quyết định', 'hàm hữu dụng', 'giá trị kỳ vọng',
}, key=len, reverse=True)
TEN_RIENG = {'PSoC', 'CyFi', 'ASTM', 'CSL', 'FAT', 'TID2013', 'ESIHE', 'RICE', 'GHMF', 'ROHIM', 'FCM', 'BiomedCLIP', 'DermNet', 'ROCOv2', 'SCIN', 'GDPCP', 'NMF', 'Borda', 'Count', 'TOPSIS', 'NeuMF', 'Mamdani', 'Milvus', 'Gauss', 'Choquet', 'Sugeno', 'Borda', 'Pearson', 'Jaccard', 'Mahalanobis', 'Minkowski', 'Wasserstein', 'Hellinger', 'Levenshtein', 'Hamming',
             'Dice', 'Tversky', 'MovieLens', 'FilmTrust', 'Netflix', 'Epinions', 'Yelp', 'Goodreads', 'Python', 'Streamlit', 'Surprise', 'LightFM',
             'RecBole', 'Transformer', 'Copeland', 'Lean', 'Gauss', 'Euclid', 'Dijkstra', 'Boolean', 'Hermitian', 'Unitary', 'Euclidean', 'Manhattan', 'Cosine', 'Embedding', 'Bayes', 'Markov', 'Lagrange', 'Taylor', 'Fourier'}
_re_latin = re.compile(r"(?<![\w>])([A-Za-z][A-Za-z0-9+@./&\-]*[A-Za-z0-9+]|[0-9]+[KM])(?![\w<])")
_re_vi = re.compile('(?<![\\wÀ-ỹ])(' + '|'.join(re.escape(t) for t in THUAT_NGU_VI) + ')(?![\\wÀ-ỹ])', re.I)


def _la_thuat_ngu(w):
    if w in TEN_RIENG:
        return True
    hoa = sum(ch.isupper() for ch in w)
    return hoa >= 2 or any(ch.isdigit() for ch in w) or re.search(r'[a-z][A-Z]', w) is not None or any(ch in w for ch in '+@')


def hl_html(html):
    """Tô thuật ngữ trong đoạn HTML có sẵn (chỉ phần chữ, bỏ qua thẻ, ô tiêu đề bảng và chú thích ảnh)."""
    out, bo = [], 0
    for ptx in re.split(r'(<[^>]+>)', html):
        if ptx.startswith('<'):
            ten = re.match(r'</?\s*(\w+)', ptx)
            if ten and ten.group(1) in ('th', 'h4', 'strong', 'b', 'figure', 'em'):
                bo += -1 if ptx.startswith('</') else 1
            out.append(ptx)
        elif bo > 0 or not ptx.strip():
            out.append(ptx)
        else:
            t = _re_vi.sub(lambda m: f'<b class="tt">{m.group(1)}</b>', ptx)
            t = _re_latin.sub(lambda m: f'<b class="tt">{m.group(1)}</b>' if _la_thuat_ngu(m.group(1)) else m.group(1), t)
            out.append(t)
    return ''.join(out)


def hl(text, nhan=True):
    """Thoát HTML rồi làm nổi nhãn đầu mục và thuật ngữ.
    Đánh dấu tay trong nội dung: **thuộc tính** (đậm, màu chữ) và {giá trị/thuật ngữ} (đậm, màu xanh)."""
    t = e(text)
    giu = []
    def _cat(html):
        giu.append(html)
        return f'\x00{len(giu) - 1}\x00'
    t = re.sub(r'\*\*(.+?)\*\*', lambda m: _cat(f'<strong class="thuoc-tinh">{m.group(1)}</strong>'), t)
    t = re.sub(r'\{(.+?)\}', lambda m: _cat(f'<b class="tt">{m.group(1)}</b>'), t)
    tien = ''
    if nhan:
        m = re.match(r'^([^:<>\x00]{2,60}?):\s', t)
        if m and '(' not in m.group(1):
            tien, t = _cat(f'<strong class="nhan">{m.group(1)}:</strong>') + ' ', t[m.end():]
    t = _re_vi.sub(lambda m: _cat(f'<b class="tt">{m.group(1)}</b>'), t)
    t = _re_latin.sub(lambda m: _cat(f'<b class="tt">{m.group(1)}</b>') if _la_thuat_ngu(m.group(1)) else m.group(1), t)
    kq = tien + t
    while '\x00' in kq:
        kq = re.sub(r'\x00(\d+)\x00', lambda m: giu[int(m.group(1))], kq)
    return kq



def ma_cb(title):
    """Mã neo ổn định cho một mục công bố (dùng cho liên kết #cb-...)."""
    t = unicodedata.normalize('NFD', title.replace('đ', 'd').replace('Đ', 'D')).encode('ascii', 'ignore').decode().lower()
    w = re.findall(r'[a-z0-9]+', t)
    m = re.search(r'\(([^()]*)\)$', t)
    duoi = ('-' + '-'.join(re.findall(r'[a-z0-9]+', m.group(1))[:4])) if m else ''
    return 'cb-' + '-'.join(w[:6]) + duoi


def activity_list(items, list_id=None, show_type=True):
    lis = []
    for it in items:
        year, typ, label, title, body = it[:5]
        tt = trang_thai(it)
        nhan = TRANG_THAI_TEN[tt] if tt else label
        t = f'<span class="type type--{tt or typ}">{nhan}</span>' if show_type else ''
        fld = field_of(title) if typ == 'cong-bo' else ''
        if fld and show_type:
            t += ''.join(f'<span class="type type--field">{dict(FIELDS)[f]}</span>' for f in fld.split())
        link = (f' <a href="{it[5]}" target="_blank" rel="noopener">{e(it[6] if len(it) > 6 else "Xem")}</a>') if len(it) > 5 else ''
        vid = next((v for k, v in VIDEO_CONG_BO.items() if title.startswith(k)), None)
        if vid and vid[0].startswith('drive:'):
            vhtml = (f'<figure class="cb-video"><iframe src="https://drive.google.com/file/d/{vid[0][6:]}/preview" title="{e(vid[2])}" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe>'
                     f'<figcaption>{e(vid[2])}</figcaption></figure>')
        elif vid:
            vhtml = (f'<figure class="cb-video"><video controls preload="none" playsinline poster="{vid[1]}" width="1280" height="720"><source src="{vid[0]}" type="video/mp4"></video>'
                     f'<figcaption>{e(vid[2])}</figcaption></figure>')
        else:
            vhtml = ''
        gt = next((v for k, v in GIOI_THIEU_CONG_BO.items() if title.startswith(k)), None)
        if gt:
            vhtml = f'<details class="cb-gt"><summary>Giới thiệu bài báo</summary><div class="cb-gt-nd">{hl_html(gt)}</div></details>' + vhtml
        sl = next((v for k, v in SLIDE_CONG_BO.items() if title.startswith(k)), None)
        if sl:
            vhtml += (f'<div class="cb-slide"><a class="cb-slide-bia" href="{sl[0]}" target="_blank" rel="noopener">'
                      f'<img src="{sl[1]}" alt="Trang bìa slide trình bày bài báo" width="1800" height="1013" loading="lazy"></a>'
                      f'<div class="cb-slide-chu"><strong>Slide trình bày ({sl[2]} trang)</strong>'
                      f'<span>Tiếng Việt, đi từ báo cáo tài chính của một doanh nghiệp ví dụ đến đại số gia tử, luật ngôn ngữ, định lý và kết quả.</span>'
                      f'<span class="cb-slide-nut"><a class="btn btn-primary btn-sm" href="{sl[0]}" target="_blank" rel="noopener">Xem slide</a>'
                      f'<a class="btn btn-sm" href="{sl[0]}" download>Tải PDF ({sl[3]})</a></span></div></div>')
        neo = f' id="{ma_cb(title)}"' if list_id and typ == 'cong-bo' else ''
        giai = 'best-paper' if 'Best Paper' in body else ''
        lis.append(f'<li{neo} data-type="{typ}" data-field="{fld}" data-status="{tt}" data-year="{nhom_nam(year)}" data-index="{chi_muc(it)}" data-award="{giai}"><time>{year}</time><div>{t}<h3>{e(title)}</h3><p>{e(body)}{link}</p>{vhtml}</div></li>')
    i = f' id="{list_id}"' if list_id else ''
    return f'<ol class="timeline"{i}>' + ''.join(lis) + '</ol>'


def course_cards(limit=None, ds=None):
    out_ = []
    for c in (ds if ds is not None else COURSES)[:limit]:
        out_.append(f'<a class="card card-link course-card" href="{c["slug"]}"><span class="num">Khóa {c["num"]}</span>'
                    f'<h3>{e(c["short"])}</h3><p class="desc">{e(c["card"])}</p>'
                    f'<p class="for">Dành cho: {e(c["audience"])}</p></a>')
    return '<div class="grid g3">' + ''.join(out_) + '</div>'


def nhom_khoa_html(the='h2'):
    '''Các khóa học xếp theo nhóm; nhóm học thuật có biểu tượng gây chú ý.'''
    out_ = ''
    for g, ten, mo_ta in GROUPS:
        ds = [c for c in COURSES if c['group'] == g]
        ic = ICON_NHOM.get(g, '')
        if any(c.get('sub') for c in ds):
            than = ''.join(f'<div class="phan-khoa"><h4 class="phan-khoa-ten">{e(sten)}</h4>' + course_cards(ds=[c for c in ds if c.get('sub') == sg]) + '</div>'
                           for sg, sten in SUBGROUPS)
        else:
            than = course_cards(ds=ds)
        out_ += (f'<div class="nhom-khoa nhom-khoa--{g}" id="nhom-{g}"><div class="nhom-khoa-dau">{ic}<div><{the}>{e(ten)}</{the}><p class="muted">{e(mo_ta)}</p></div>'
                 f'<span class="nhom-khoa-so">{len(ds)} khóa</span></div>' + than + '</div>')
    return out_


def track_html():
    return '<ol class="track">' + ''.join(f'<li><b>{e(b)} · Khóa {e(n)}</b><span>{e(s)}</span></li>' for n, b, s in TRACK) + '</ol>'


# ---------------------------------------------------------------- Năm mới 2027 (tự hiện theo ngày, xem js/site.js)
NAM_MOI_TU, NAM_MOI_DEN = '2026-12-24', '2027-01-16'


def nam_moi_bar():
    return (f'<div class="nm-bar" data-tu="{NAM_MOI_TU}" data-den="{NAM_MOI_DEN}" hidden><div class="wrap nm-bar-in">'
            '<p><strong>Chúc mừng năm mới 2027</strong><span>Pitech Lab cảm ơn mọi người đã đồng hành trong năm 2026.</span></p>'
            '<span class="nm-phao" aria-hidden="true"><canvas width="150" height="60"></canvas></span>'
            '<a href="#nam-2026">Xem Pitech Lab năm 2026</a>'
            f'<button class="icon-btn nm-dong" type="button" aria-label="Đóng lời chúc">{ICON["close"]}</button></div></div>')


def nam_moi_section():
    pubs = [a for a in ACTIVITIES if a[1] == 'cong-bo' and a[0].startswith('2026')]
    best = sum(1 for a in pubs if 'Best Paper' in a[4])
    so = [(str(len(pubs)), 'công bố trong năm 2026', 'hoat-dong.html?type=cong-bo&year=2026#act-list'),
          (str(best), 'bài đạt Best Paper Award (SCI-2026, ICMEET-2026)', 'hoat-dong.html?award=best-paper#act-list'),
          ('18', 'năng lực AI Agent trên WebDoc Genadata, thêm lớp Big Data', 'webdoc.html#nang-luc'),
          (str(len(COURSES)), 'khóa học, từ Toán học thuật, logic mờ, đại số gia tử đến Agentic AI', 'khoa-hoc.html')]
    o = ''.join(f'<li><a href="{h}"><strong>{n}</strong><span>{e(t)}</span></a></li>' for n, t, h in so)
    neo = lambda dau: 'hoat-dong.html#' + ma_cb(next(a[3] for a in ACTIVITIES if a[3].startswith(dau)))
    noi_bat = [('Ảnh da liễu open-set trên đặc trưng DINOv2 đông cứng', 'Hội nghị CSA 2026', neo('Towards Open-Set Dermatology')),
               ('Tìm đúng K ảnh gần nhất bằng một chỉ mục (AMQB)', 'Preprint, tháng 12/2026', neo('Certified Top-K Search')),
               ('Học trọng số hợp nhất đặc trưng CNN và Transformer', 'Preprint, tháng 10/2026', neo('Learning Linear Fusion Weights'))]
    nb = ''.join(f'<li><a href="{h}">{e(t)}</a><span>{e(m)}</span></li>' for t, m, h in noi_bat)
    return (f'<section class="section nm-sec" id="nam-2026" data-tu="{NAM_MOI_TU}" data-den="{NAM_MOI_DEN}" hidden><div class="wrap">'
            '<div class="nm-head"><h2>Pitech Lab năm 2026</h2><p class="lead-sm">Một năm nghiên cứu, làm sản phẩm và đào tạo. Cảm ơn đối tác, đồng nghiệp, học viên và sinh viên đã cùng Lab đi qua năm 2026.</p></div>'
            f'<ul class="nm-so-lieu">{o}</ul>'
            f'<div class="nm-duoi"><div><h3>Kết quả nổi bật</h3><ul class="nm-noi-bat">{nb}</ul></div>'
            '<blockquote class="nm-loi-chuc"><p>Năm 2027, Pitech Lab tiếp tục nghiên cứu phương pháp mới có nền tảng toán học, đưa kết quả vào sản phẩm và các khóa học. '
            'Chúc mọi người năm mới an khang, nhiều sức khỏe và thành công.</p><footer>Pitech Lab</footer></blockquote></div>'
            '</div></section>')


# ---------------------------------------------------------------- Trang chủ
def build_index():
    hero = f'''<section class="hero"><div class="wrap hero-grid">
<div>
  <h1>Nghiên cứu AI, làm sản phẩm và đào tạo từ bài toán thật<span class="dot-accent">.</span></h1>
  <p class="lead lead-noi">Pitech Lab thuộc Innotech Solutions. Chúng tôi nghiên cứu phương pháp mới về <b>truy vấn ảnh</b>, <b>hệ gợi ý</b>, <b>hỗ trợ ra quyết định</b> bằng <b>logic mờ</b> và <b>đại số gia tử</b>, <b>hệ đa tác tử</b>; công bố tại các tạp chí, hội nghị quốc tế; và đưa kết quả vào Hệ thống CNTT thực tế: <a class="sp" href="webdoc.html">Document AI</a> quản lý và khai thác tài liệu; <a class="sp" href="poseai.html">PoseAI</a> dùng camera và cảm biến để chấm điểm tư thế, đếm số lần tập, cảnh báo nguy cơ chấn thương, có giảng viên kiểm duyệt; <a class="sp" href="face-recognition.html">Phần mềm điểm danh bằng khuôn mặt</a>.</p>
  <ul class="doi-tuong" aria-label="Lab đồng hành cùng">
    <li><a href="khoa-hoc.html#nhom-hoc-thuat"><span class="dt-ic">{ICON_NHOM['hoc-thuat']}</span><span><strong>Nghiên cứu sinh, học viên cao học, giảng viên và người làm nghiên cứu</strong><small>Phương pháp, nền tảng toán học, thực nghiệm và công bố quốc tế</small></span></a></li>
    <li><a href="khoa-hoc.html#nhom-ky-su"><span class="dt-ic">{ICON_NHOM['ky-su']}</span><span><strong>Kỹ sư AI, Khoa học dữ liệu và Công nghệ thông tin</strong><small>Làm sản phẩm thật, từ mô hình học máy đến AI Agent</small></span></a></li>
  </ul>
  <div class="actions"><a class="btn btn-primary" href="khoa-hoc.html">Xem các khóa học{ARROW}</a><a class="btn btn-ghost" href="nghien-cuu.html">Hướng nghiên cứu</a></div>
  <ul class="hero-facts">
    <li><strong>3</strong> hướng nghiên cứu</li><li><strong>3</strong> sản phẩm</li><li><strong>{len(COURSES)}</strong> khóa học</li><li><strong>1</strong> đề tài NAFOSTED đang thực hiện</li>
  </ul>
</div>
<figure class="hero-art"><span class="nm-so" aria-hidden="true">2027</span><img src="assets/img/hero-knot.webp" width="900" height="900" alt="Nút ba lá bằng thủy tinh xanh ngọc; trên thân là ảnh y tế được truy vấn, sơ đồ hệ gợi ý nhóm, luật ngôn ngữ của đại số gia tử, khóa an toàn thông tin và cảm biến IoT trên đồng ruộng" fetchpriority="high"></figure>
</div></section>'''
    hero = nam_moi_bar() + hero + nam_moi_section()

    dirs = ''.join(f'<a class="dir-card" href="nghien-cuu.html#{d["id"]}"><div class="dir-media t{i}"><span class="n">0{i}</span>'
                   f'<img src="assets/img/huong-{i}.webp" width="640" height="640" loading="lazy" alt=""></div>'
                   f'<h3>{e(d["name"])}{UPRIGHT}</h3><p>{e(d["short"])}</p></a>' for i, d in enumerate(DIRECTIONS, start=1))
    research = section(head('Hướng nghiên cứu', 'Mỗi nghiên cứu gồm đề xuất phương pháp, cơ sở toán học và thực nghiệm so với các phương pháp hiện có, hướng tới công bố quốc tế.') +
                       f'<div class="dir-cards">{dirs}</div>')

    products = section(head('Sản phẩm từ nghiên cứu', 'Ba sản phẩm đang chạy, đều bắt nguồn từ đề tài và bài toán thật.') + f'''
<div class="split split--media">
  <figure class="figure"><img src="assets/img/webdoc-hoi-dap.webp" width="1600" height="770" loading="lazy" alt="Màn hình WebDoc Genadata: người dùng hỏi về quy định đào tạo tiến sĩ, hệ thống trả về hai tài liệu liên quan kèm trích đoạn."><figcaption>WebDoc Genadata: hỏi bằng tiếng Việt, trả lời kèm tài liệu gốc.</figcaption></figure>
  <div>
    <ul class="rows">
      <li><div><h3><a href="webdoc.html">WebDoc Genadata</a></h3></div><div><p>Tài liệu và AI Agent cho tổ chức: hỏi đáp có trích dẫn, phân tích số liệu, bóc tách bản vẽ và biểu mẫu, hàng chờ duyệt, trong đúng phạm vi quyền của từng người.</p></div></li>
      <li><div><h3><a href="poseai.html">PoseAI</a></h3></div><div><p>Phân tích tư thế vận động của sinh viên bằng camera, cảm biến và 7 agent; giảng viên duyệt kết quả trước khi chốt điểm.</p></div></li>
      <li><div><h3><a href="face-recognition.html">Điểm danh bằng khuôn mặt</a></h3></div><div><p>Nhận diện khuôn mặt bằng embedding, tìm kiếm nhanh với FAISS, có nhật ký và báo cáo.</p></div></li>
    </ul>
    <p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="san-pham.html">Tất cả sản phẩm</a></p>
  </div>
</div>''', mist=True)

    courses = section(head('Khóa học', f'{len(COURSES)} khóa học chia ba nhóm: khóa học cho học thuật, khóa học cho kỹ sư AI, khoa học dữ liệu và lập trình, và khóa AI cho người đi làm không cần lập trình.') +
                      nhom_khoa_html('h3') +
                      f'<p style="margin-top:24px"><a class="more-link" href="khoa-hoc.html">Lộ trình học{ARROW}</a></p>')

    leader = PEOPLE[0]
    team = section(f'''<div class="leader">
<img src="{leader['photo']}" width="900" height="1200" loading="lazy" alt="Chân dung TS. Ngô Hoàng Huy">
<div><span class="kicker">Đội ngũ</span><h2 style="margin-top:6px">{e(leader['name'])}</h2><p class="role">Trưởng Lab</p>
<p>{e(leader['unit'])}. {e(leader['bio'])}</p>
<p class="muted">Cùng các thành viên: TS. Trần Trung, Ngô Nguyên Khôi, ThS. Phạm Thị Ngọc, TS. Nguyễn Trịnh Nguyên.</p>
<div class="actions"><a class="btn btn-ghost" href="team.html">Xem lý lịch khoa học</a></div></div></div>''', mist=True)

    recent = section(head('Công bố và đề tài gần đây') + activity_list(ACTIVITIES[:6]) +
                     f'<p style="margin-top:20px"><a class="more-link" href="hoat-dong.html">Xem tất cả{ARROW}</a></p>')

    sap = section(head('Sự kiện sắp diễn ra') + '<div class="sk-ds sk-ds--gon">' + ''.join(su_kien_the(ev, gon=True) for ev in EVENTS) + '</div>'
                  + f'<p style="margin-top:20px"><a class="more-link" href="su-kien.html">Tất cả sự kiện{ARROW}</a></p>', id='su-kien-trang-chu')
    body = hero + research + products + sap + courses + team + recent + cta(
        'Có bài toán cần nghiên cứu hoặc cần đội làm sản phẩm AI?',
        'Gửi mô tả ngắn, Lab sẽ phản hồi để trao đổi phạm vi và cách thử nghiệm đầu tiên.')
    out('index.html', page('index.html', 'Pitech Lab', 'Pitech Lab (Innotech Solutions): nghiên cứu trí tuệ nhân tạo, sản phẩm WebDoc Genadata và PoseAI, khóa học Toán học thuật, logic mờ, đại số gia tử, học máy, LLMs, hệ gợi ý và Agentic AI.',
                           'home', body, full_title='Pitech Lab | Nghiên cứu AI, sản phẩm và đào tạo kỹ sư AI'))


# ---------------------------------------------------------------- Sự kiện
# den: ngày cuối của khoảng thời gian dự kiến (YYYY-MM-DD); sau ngày này thẻ tự chuyển sang "Đã diễn ra" (site.js)
EVENTS = [
    dict(
        ma='hoi-thao-poseai-2027',
        ten='Hội thảo khoa học: Ứng dụng AI và Big Data trong đánh giá thể chất và tối ưu hóa chương trình Giáo dục thể chất tại các trường đại học sư phạm trong bối cảnh chuyển đổi số',
        thoi_gian='Dự kiến tháng 10 hoặc 11/2027, buổi sáng',
        den='2027-11-30',
        dia_diem='Trường Đại học Sư phạm Hà Nội 2, Phú Thọ',
        hinh_thuc='Trực tiếp kết hợp trực tuyến',
        loai='Hội thảo khoa học',
        khuon_kho='Đề tài nghiên cứu ứng dụng NAFOSTED mã số NCUD.10-2025.08',
        tom_tat=('Công bố kết quả nghiên cứu giai đoạn đầu và kết quả thử nghiệm lần thứ nhất của hệ thống PoseAI, hệ thống AI và IoT đánh giá thể chất sinh viên; '
                 'lấy ý kiến chuyên gia Giáo dục thể chất, Khoa học thể thao và AI để hoàn thiện mô hình, thống nhất tiêu chí chấm kỹ thuật động tác trước khi mở rộng thử nghiệm.'),
        noi_dung=[
            'Thực trạng công tác đánh giá thể chất sinh viên tại các trường đại học sư phạm',
            'Hệ thống PoseAI: kiến trúc đa tác tử phân tích tư thế vận động thời gian thực bằng camera (33 điểm mốc khung xương), giảng viên kiểm duyệt kết quả AI; trình diễn trực tiếp',
            'PoseSense: đo lực cơ và phản xạ bằng bàn đặt chân gắn cảm biến lực, cảm biến điện cơ (EMG), cảm biến quán tính (IMU) và cảm biến nhịp tim',
            'PoseTrain: lõi tập luyện cá nhân hóa và bảng theo dõi chỉ số thể chất sinh viên trên nền tảng học tập',
            'Kết quả bước đầu: đối chiếu AI với chấm điểm của giảng viên (đếm số lần tập, đo góc khớp, phát hiện lỗi kỹ thuật)',
            'Đánh giá độ chính xác của bộ chẩn đoán phiên tập PoseDx trên dữ liệu chuẩn và video do giảng viên gán nhãn',
            'Hệ thống mã lỗi kỹ thuật động tác (squat, plank, gập bụng) và gợi ý khắc phục',
            'Bảo mật và quản trị dữ liệu thể chất: phân quyền theo vai trò, nhật ký kiểm duyệt, mã hóa dữ liệu, định hướng hạ tầng Big Data',
            'Kinh nghiệm triển khai thử nghiệm: đặt camera, thu thập dữ liệu và phối hợp kiểm duyệt với giảng viên',
        ],
        lien_quan=[('poseai.html', 'PoseAI')],
    ),
]


def su_kien_the(ev, gon=False):
    lq = ''.join(f'<a class="btn btn-ghost btn-sm" href="{h}">Xem {e(t)}</a>' for h, t in ev['lien_quan'])
    meta = (f'<dl class="sk-meta"><div><dt>Thời gian</dt><dd>{e(ev["thoi_gian"])}</dd></div>'
            f'<div><dt>Địa điểm</dt><dd>{e(ev["dia_diem"])}</dd></div>'
            f'<div><dt>Hình thức</dt><dd>{e(ev["hinh_thuc"])}</dd></div>')
    if not gon:
        meta += f'<div><dt>Khuôn khổ</dt><dd>{e(ev["khuon_kho"])}</dd></div>'
    meta += '</dl>'
    nd = '' if gon else ('<h4 class="sk-h">Nội dung chính</h4><ul class="sk-nd">' + ''.join(f'<li>{e(x)}</li>' for x in ev['noi_dung']) + '</ul>')
    ten = f'<a href="su-kien.html#{ev["ma"]}">{e(ev["ten"])}</a>' if gon else e(ev['ten'])
    return (f'<article class="su-kien" id="{ev["ma"] if not gon else ""}" data-den="{ev["den"]}">'
            f'<p class="sk-loai"><span class="sk-nhan">Sắp diễn ra</span>{e(ev["loai"])}</p>'
            f'<h3>{ten}</h3>{meta}<p class="sk-tt">{e(ev["tom_tat"])}</p>{nd}'
            f'<div class="sk-nut">{lq}</div></article>').replace(' id=""', '')


def build_events():
    the = ''.join(su_kien_the(ev) for ev in EVENTS)
    body = page_hero('Sự kiện', 'Hội thảo, trình diễn sản phẩm và các buổi chia sẻ của Pitech Lab cùng các đơn vị đối tác. Thời gian ghi "dự kiến" sẽ được cập nhật khi có lịch chính thức.',
                     [('index.html', 'Trang chủ'), (None, 'Sự kiện')])
    body += section(head('Sắp diễn ra') + f'<div class="sk-ds" data-sk="sap">{the}</div>', id='sap-dien-ra')
    body += section(head('Đã diễn ra') + '<div class="sk-ds" data-sk="da"></div><p class="muted sk-trong">Các sự kiện đã diễn ra sẽ được lưu tại đây, kèm ảnh, video và tài liệu.</p>', id='da-dien-ra', mist=True)
    out('su-kien.html', page('su-kien.html', 'Sự kiện', 'Sự kiện của Pitech Lab: hội thảo khoa học, trình diễn PoseAI và các sản phẩm, buổi chia sẻ chuyên môn.', 'about', body))


# ---------------------------------------------------------------- Nghiên cứu
def minh_hoa(ten, alt, w=1800, h=900, cls=''):
    return f'<figure class="minh-hoa {cls}"><img src="assets/img/mh-{ten}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt}"></figure>'


BIA_KHOA = {'01': ('khoa-01-toan', 'Minh họa Ngôn ngữ Toán học cho nghiên cứu học thuật: phân phối xác suất, đường đi theo gradient trên đường đồng mức, hai vector và một đồ thị.'),
            '02': ('khoa-02-du-lieu', 'Minh họa Phân tích dữ liệu: bảng dữ liệu thô, biểu đồ sau chuẩn hóa và ba cụm điểm.'),
            '03': ('khoa-03-hoc-may', 'Minh họa Học máy: đường hồi quy, mạng nơ-ron và Transformer dự đoán từ tiếp theo.'),
            '04': ('khoa-04-thuc-chien', 'Minh họa AI thực chiến: một yêu cầu tạo ra văn bản, trang trình bày, hình ảnh, âm thanh; không cần biết lập trình.'),
            '05': ('khoa-05-ky-su-ai', 'Minh họa Kỹ sư AI: người dùng hỏi AI Agent, agent gọi công cụ trên WebDoc Genadata, AgentOps theo dõi độ chính xác, chi phí, độ trễ.'),
            '06': ('khoa-06-agentic', 'Minh họa Agentic AI: vòng ReAct suy nghĩ, hành động, quan sát; MCP server; tác tử điều phối và các tác tử con.'),
            '07': ('khoa-07-truy-van-vector', 'Minh họa truy vấn trên không gian vector: ảnh truy vấn được chiếu vào không gian đặc trưng, các điểm gần nhất được xếp thành danh sách Top-K.'),
            '08': ('khoa-08-goi-y-nhom', 'Minh họa hệ gợi ý nhóm: đánh giá của ba thành viên được tổng hợp bằng tích phân Choquet và Borda thành danh sách gợi ý chung.'),
            '09': ('khoa-09-quyet-dinh', 'Minh họa hệ hỗ trợ quyết định: ma trận đa tiêu chí của ba phương án, bước suy luận có giải thích và phương án được chọn.'),
            '10': ('khoa-10-logic-mo', 'Minh họa logic mờ và các mở rộng: độ thuộc của tập mờ; độ thuộc, độ do dự, độ không thuộc của tập mờ trực cảm; ba thành phần T, I, F của neutrosophic; bốn thành phần của tập mờ bức tranh.'),
            '11': ('khoa-11-dai-so-gia-tu', 'Minh họa đại số gia tử: thang hạng từ có thứ tự được định lượng trên đoạn [0, 1], một luật ngôn ngữ và đường nội suy qua các điểm luật.'),
            '12': ('khoa-12-do-do', 'Minh họa độ đo: quả cầu đơn vị của L1, L2, L∞; góc cosine giữa hai vector; các đường mức Mahalanobis; hai tập giao nhau cho Jaccard.')}


def build_research():
    blocks = []
    for d in DIRECTIONS:
        topics = ''.join(f'<li><h3>{e(t)}</h3><p>{e(b)}</p></li>' for t, b in d['topics'])
        blocks.append(f'<article class="direction" id="{d["id"]}"><div><img class="dir-img" src="assets/img/{d["id"]}.webp" width="640" height="640" loading="lazy" alt=""><span class="dir-label">{d["label"]}</span><h2>{e(d["name"])}</h2>'
                      f'<p>{e(d["intro"])}</p><p class="muted">{e(d["focus"])}</p>{chips(d["tags"])}</div>'
                      f'<ul class="topic-list">{topics}</ul></article>')
    body = page_hero('Hoạt động nghiên cứu khoa học',
                     'Pitech Lab nghiên cứu phương pháp mới, chứng minh cơ sở toán học, đánh giá thực nghiệm và đưa kết quả vào sản phẩm cho y tế, công nghiệp, nông nghiệp, kinh tế, kinh doanh và tài chính.',
                     [('index.html', 'Trang chủ'), (None, 'Nghiên cứu')])
    body += section(''.join(blocks))
    body += section(head('Minh họa: truy vấn ảnh y tế', 'Kết quả tìm ảnh của phương pháp học độ đo trên nhiều đặc trưng đông cứng mà Lab đang hoàn thiện, so với cách ghép nối đặc trưng thông thường. Mỗi khung có ảnh truy vấn bên trái, hàng trên là 5 ảnh phương pháp đề xuất trả về, hàng dưới là 5 ảnh của cách ghép nối; dấu ✓ là ảnh đúng nhãn.') + '''<div class="figs figs--rong">
<figure><img src="assets/img/cbir-y-te-scin.webp" width="1800" height="620" loading="lazy" alt="Ảnh da liễu truy vấn bệnh lang ben và hai hàng kết quả: phương pháp đề xuất trả về 5 ảnh lang ben, cách ghép nối trả về 5 ảnh bệnh khác."><figcaption>Ảnh da liễu chụp bằng điện thoại (bộ dữ liệu SCIN): ảnh truy vấn là lang ben. Phương pháp đề xuất trả về 5 ảnh cùng bệnh dù vùng da, màu da và điều kiện chụp khác nhau; cách ghép nối trả về các bệnh viêm da khác.</figcaption></figure>
<figure><img src="assets/img/cbir-y-te-rocov2.webp" width="1800" height="620" loading="lazy" alt="Ảnh X-quang cột sống thắt lưng nhìn nghiêng và hai hàng kết quả: phương pháp đề xuất trả về ảnh cột sống nhìn nghiêng, cách ghép nối trả về ảnh X-quang ổ bụng."><figcaption>Ảnh X-quang (bộ dữ liệu ROCOv2): ảnh truy vấn là cột sống thắt lưng nhìn nghiêng. Phương pháp đề xuất trả về ảnh cột sống cùng hướng chụp; cách ghép nối trả về ảnh X-quang ổ bụng, chỉ giống về loại ảnh.</figcaption></figure>
</div><p class="note-sm">Đây là các ví dụ được chọn để minh họa, không đại diện cho kết quả trung bình và không phải bằng chứng về độ chính xác chẩn đoán lâm sàng.</p>''', mist=True)
    body += section(head('Minh họa: tìm đúng K ảnh gần nhất bằng một chỉ mục', 'Khi mỗi ảnh được mô tả bằng nhiều đặc trưng, điểm hợp nhất là tổng có trọng số của các khoảng cách Mahalanobis. Các chỉ mục vector thông dụng không tìm trực tiếp theo điểm này, nên thường phải quét toàn bộ kho ảnh. Phương pháp AMQB đưa bài toán về một chỉ mục tích trong duy nhất và có chứng minh rằng K kết quả trả về trùng với kết quả quét toàn bộ.') + '''<div class="figs figs--rong">
<figure><img src="assets/img/amqb-quy-trinh.webp" width="1600" height="524" loading="lazy" alt="Sơ đồ các bước của AMQB: chỉ mục dựng sẵn, tìm hạt giống Top-K, dò từng đặc trưng, đặt ngưỡng và dừng sớm, thu hẹp khoảng, tìm theo vùng, kiểm tra lại để ra Top-K."><figcaption>Các bước của AMQB trên một chỉ mục dùng chung: tìm K ảnh ban đầu, dò nhanh từng đặc trưng để khoanh khoảng khoảng cách, đặt ngưỡng, tìm một lần theo vùng rồi tính lại điểm chính xác cho số ít ảnh còn lại. Mũi tên nét đứt là trường hợp dừng sớm.</figcaption></figure>
<figure><img src="assets/img/amqb-mot-chi-muc.webp" width="1600" height="661" loading="lazy" alt="Hai hình: bên trái, vector ảnh được nâng lên một parabol để phép tìm theo tích trong trả về đúng một quả cầu khoảng cách; bên phải, mọi truy vấn và trọng số mới đều dùng lại cùng một chỉ mục."><figcaption>Mỗi ảnh được lưu một lần dưới dạng vector nâng chiều. Phép tìm theo tích trong khi đó trả về đúng các ảnh nằm trong một quả cầu khoảng cách (trái). Truy vấn mới, bộ trọng số mới hay số K mới chỉ thay vector truy vấn, không phải dựng lại chỉ mục (phải).</figcaption></figure>
<figure><img src="assets/img/amqb-dermnet.webp" width="1600" height="508" loading="lazy" alt="Biểu đồ thanh trên bộ ảnh da liễu DermNet với bốn đặc trưng và 100 truy vấn: thời gian trung bình mỗi truy vấn và số ảnh phải kiểm tra, so sánh quét toàn bộ với hai biến thể AMQB."><figcaption>Thử nghiệm trên bộ ảnh da liễu DermNet với bốn đặc trưng và 100 truy vấn: quét toàn bộ phải tính điểm cho 4.471 ảnh, AMQB chỉ kiểm tra khoảng 67 ảnh mỗi truy vấn và vẫn trả về đúng danh sách K ảnh như quét toàn bộ (trái: thời gian, mili giây mỗi truy vấn; phải: số ảnh được kiểm tra, thang log).</figcaption></figure>
</div><p class="note-sm">Hình lấy từ bản thảo đầy đủ đang chuẩn bị gửi tạp chí; báo cáo ngắn đã đăng dạng preprint trên <a href="https://www.researchgate.net/publication/419336930_Certified_Top-K_Search_for_Weighted_Sums_of_Mahalanobis_Distances_with_One_Inner-Product_Index">ResearchGate</a>.</p>''')
    body += section(head('Cách Lab làm nghiên cứu', 'Mỗi hướng đi từ một kết quả nền tảng vững chắc đến chuỗi công bố tiếp theo. Tác giả kiểm tra lập luận và chịu trách nhiệm về nội dung công bố.') +
                    '<div class="narrow">' + steps([
                        ('Xây dựng kết quả nền tảng', 'Bài công bố đầu tiên đặt nền cho cả hướng nghiên cứu: phương pháp đề xuất, đầy đủ dữ liệu, cơ sở toán học và thực nghiệm so sánh với các phương pháp hiện có. Bộ mã, dữ liệu và kết quả thực nghiệm được chuẩn hóa để từ đó phát triển các nghiên cứu tiếp theo.'),
                        ('Mở rộng và liên lĩnh vực', 'Xây dựng các kết quả mở rộng và liên lĩnh vực trên kết quả nền tảng: khảo sát tài liệu, lập lưới thực nghiệm, chạy song song, thống kê, phân tích loại bỏ (ablation) và phản biện nội bộ.'),
                        ('Kiểm tra và công bố', 'Tác giả kiểm tra lập luận và chứng minh, chọn kết quả đưa vào bài và chịu trách nhiệm về nội dung. Mục tiêu là tạp chí thuộc danh mục Scopus và Web of Science.'),
                    ]) + '</div>', mist=True)
    body += section(head('Công bố gần đây') + activity_list([a for a in ACTIVITIES if a[1] == 'cong-bo'][:5]) + f'<p style="margin-top:20px"><a class="more-link" href="hoat-dong.html">Xem tất cả{ARROW}</a></p>')
    body += cta('Bạn có bài toán cần nghiên cứu?', 'Pitech Lab cùng doanh nghiệp, trường đại học và viện nghiên cứu xây dựng đề tài và thử nghiệm giải pháp.')
    out('nghien-cuu.html', page('nghien-cuu.html', 'Nghiên cứu', 'Ba hướng nghiên cứu của Pitech Lab: Trí tuệ nhân tạo và Khoa học dữ liệu; An toàn thông tin và tính toán tin cậy; AIoT và hệ thống thông minh.', 'research', body))


# ---------------------------------------------------------------- Sản phẩm
def build_products():
    body = page_hero('Sản phẩm phát triển từ nghiên cứu', 'Các nền tảng Pitech Lab xây dựng, từ quản lý tài liệu có AI Agent đến phân tích vận động bằng thị giác máy tính.',
                     [('index.html', 'Trang chủ'), (None, 'Sản phẩm')])
    items = f'''
<article class="product"><div><span class="kicker">Quản lý tài liệu</span><h2>WebDoc Genadata</h2>
<p>Nền tảng quản lý, tìm kiếm và khai thác tài liệu đa định dạng tích hợp AI Agent: một kho chung cho mọi phòng ban, tìm bằng câu hỏi tiếng Việt hoặc theo metadata, trả lời kèm nguồn trong đúng phạm vi quyền của từng người. AI Agent trích hồ sơ thành dữ liệu, trả lời câu hỏi động theo ngữ cảnh người hỏi, bóc tách bản vẽ và biểu mẫu, đề xuất sửa dữ liệu qua hàng chờ duyệt; có câu chuyện minh họa ở một công ty cấp thoát nước.</p>
{chips(['AI Agent', 'RAG', 'Trả lời theo ngữ cảnh', 'OCR tiếng Việt', 'RBAC/ABAC', 'Hàng chờ duyệt'])}<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="webdoc.html">Xem chi tiết</a></p></div>
<div class="visual"><img src="assets/img/webdoc-tim-kiem.webp" width="1600" height="722" loading="lazy" alt="Màn hình tìm kiếm tài liệu nâng cao của WebDoc Genadata với các trường tên, loại, chủ sở hữu và ngày tạo."></div></article>
<article class="product"><div><span class="kicker">AI cho giáo dục thể chất</span><h2>PoseAI</h2>
<p>Phân tích tư thế vận động của sinh viên theo thời gian thực bằng camera, cảm biến và 7 AI agent; chấm điểm, đếm số lần, cảnh báo nguy cơ chấn thương. Giảng viên kiểm duyệt trước khi chốt điểm.</p>
{chips(['Pose estimation', 'Cảm biến IMU', 'Multi-agent', 'Human-in-the-loop'])}<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="poseai.html">Xem chi tiết và video</a></p></div>
<div class="visual"><img src="assets/img/poseai-khung-xuong.svg" width="800" height="560" loading="lazy" alt="Minh họa khung xương người đang squat với các điểm mốc và góc đầu gối được đo."></div></article>
<article class="product"><div><span class="kicker">Thị giác máy tính</span><h2>Điểm danh bằng nhận diện khuôn mặt</h2>
<p>Ghi nhận điểm danh lớp học, phòng lab hoặc văn phòng mà không cần thẻ: phát hiện khuôn mặt, so khớp embedding với hồ sơ đã đăng ký, lưu nhật ký và xuất báo cáo.</p>
{chips(['MTCNN', 'FaceNet', 'FAISS', 'Nhật ký kiểm tra'])}<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="face-recognition.html">Xem chi tiết</a></p></div>
<div class="visual"><img src="assets/img/face-embedding.svg" width="800" height="560" loading="lazy" alt="Minh họa: ảnh khuôn mặt được chuyển thành vector rồi so với các vector đã đăng ký để tìm người gần nhất."></div></article>'''
    body += section(items)
    body += cta('Muốn xem sản phẩm chạy trên dữ liệu của bạn?', 'Lab demo trực tiếp trên bộ dữ liệu mẫu của đơn vị, sau đó cùng khảo sát để chốt phạm vi.', label='Đặt lịch demo')
    out('san-pham.html', page('san-pham.html', 'Sản phẩm', 'Sản phẩm của Pitech Lab: WebDoc Genadata, PoseAI và hệ thống điểm danh bằng nhận diện khuôn mặt.', 'products', body))


def nang_luc(items, hai_cot=False):
    """items: (tiêu đề, mô tả, chân thẻ[, nhãn chân thẻ])"""
    return f'<div class="kb-grid{" kb-2" if hai_cot else ""}">' + ''.join(
        f'<article class="kb"><h3>{e(it[0])}</h3><p class="kb-mo">{it[1]}</p><p class="kb-vd"><span>{it[3] if len(it) > 3 else "Ví dụ"}</span>{it[2]}</p></article>'
        for it in items) + '</div>'


def cau_chuyen(items):
    """items: (thời điểm, người dùng, câu hỏi/tình huống, agent làm, kết quả)"""
    out = []
    for i, (luc, ai, q, lam, kq) in enumerate(items, 1):
        out.append(f'<li><div class="st-meta"><span class="st-n">{i}</span><p class="st-luc">{e(luc)}</p><p class="st-ai">{e(ai)}</p></div>'
                   f'<div class="st-body"><p class="kb-q">{q}</p><dl><dt>Agent làm</dt><dd>{lam}</dd><dt>Kết quả</dt><dd>{kq}</dd></dl></div></li>')
    return '<ol class="story">' + ''.join(out) + '</ol>'


def build_webdoc():
    body = page_hero('WebDoc Genadata: nền tảng tài liệu và AI Agent cho tổ chức',
                     'Một kho tài liệu và dữ liệu dùng chung cho mọi phòng ban. AI Agent đọc hồ sơ, hỏi đáp có trích dẫn, phân tích số liệu, bóc tách bản vẽ, biểu mẫu và đề xuất sửa dữ liệu, luôn trong đúng phạm vi quyền của từng người. Mọi thay đổi dữ liệu đều qua người duyệt. Dùng cho cơ quan hành chính, trường học, doanh nghiệp và đơn vị quản lý hạ tầng.',
                     [('index.html', 'Trang chủ'), ('san-pham.html', 'Sản phẩm'), (None, 'WebDoc Genadata')],
                     '<div class="actions"><a class="btn btn-primary" href="#nang-luc">Xem năng lực AI</a><a class="btn btn-ghost" href="#chuyen-sau">ABAC, định tuyến, metadata</a><a class="btn btn-ghost" href="#ky-thuat">Kỹ thuật bên trong</a><a class="btn btn-ghost" href="#big-data">Big Data</a><a class="btn btn-ghost" href="#cau-chuyen">Minh họa triển khai</a></div>')
    body += section(head('Bài toán chung của các tổ chức', 'Tài liệu đã được lưu và tìm được, nhưng cán bộ vẫn phải tự đọc từng tệp, tự đối chiếu số liệu giữa các văn bản và tự tổng hợp báo cáo.') + cards([
        ('Hồ sơ, tài liệu', 'Nhiều, khó đối chiếu', 'Công văn, hợp đồng, biên bản, hồ sơ chuyên môn, bản vẽ, biểu mẫu; nhiều bản scan cũ, mờ, nghiêng; nhiều phiên bản của cùng một văn bản.', None, None),
        ('Số liệu', 'Nằm ở nhiều nơi', 'CSDL nghiệp vụ, phần mềm kế toán, bảng Excel cũ, tài liệu giấy; nhiều chỗ lệch nhau, không rõ bản nào là chính thức.', None, None),
        ('Quy trình', 'Một việc qua nhiều bộ phận', 'Văn thư, chuyên môn, kế hoạch, vật tư, tài chính, lãnh đạo. Hồ sơ dễ quá hạn, thiếu thông tin hoặc mất dấu người chịu trách nhiệm.', None, None),
    ]))
    body += section(head('Ba điều kiện không đổi', 'Agent được thêm vào WebDoc, không đứng ngoài WebDoc.') + cards([
        ('1', 'Kế thừa quyền của WebDoc', 'Agent không có bảng người dùng riêng. Mỗi yêu cầu mang quyền của chính người hỏi; cán bộ phụ trách đơn vị nào chỉ thấy dữ liệu đơn vị đó.', None, None),
        ('2', 'AI chỉ đề xuất, có nguồn', 'Mỗi khẳng định gắn với trang tài liệu hoặc bảng dữ liệu nguồn. Không đủ căn cứ thì nói không đủ căn cứ, không đoán số liệu.', None, None),
        ('3', 'Ghi dữ liệu phải qua người duyệt', 'Agent chỉ đọc dữ liệu. Đề xuất sửa vào hàng chờ duyệt; người có thẩm quyền duyệt, sửa rồi duyệt, hoặc từ chối. Hết hạn duyệt thì đề xuất tự hủy.', None, None),
    ]), mist=True)

    body += section(head('Năng lực AI Agent', 'Mười tám năng lực dùng chung, cấu hình theo nghiệp vụ từng tổ chức bằng bộ kỹ năng, danh mục công cụ và quyền, không viết lại cho từng nơi.') +
        '<h3 class="kb-group">Hồ sơ và tài liệu</h3>' + nang_luc([
        ('Tiếp nhận văn bản và giao việc', 'Đọc văn bản đến (OCR nếu cần), trích nơi gửi, nội dung, thời hạn, đơn vị liên quan; đề xuất phòng xử lý, người phụ trách, hạn xử lý theo quy tắc tổ chức. Người có thẩm quyền xác nhận.',
         'công văn đến ở cơ quan hành chính, đơn thư ở trường học, yêu cầu khách hàng ở doanh nghiệp.'),
        ('Trích hồ sơ thành dữ liệu', 'Trích các trường theo mẫu từng loại hồ sơ; mã kiểm tra danh mục, ngày tháng, mã tham chiếu phải có trong CSDL, giá trị lệch so với dữ liệu hiện có. Bản trùng bỏ qua; độ tin cậy thấp chuyển người kiểm tra.',
         'hợp đồng, hồ sơ tuyển sinh, hồ sơ hoàn công, biên bản nghiệm thu.'),
        ('Hỏi đáp có trích dẫn', 'Tìm lai theo từ khóa và ngữ nghĩa trên tài liệu người hỏi được xem; mọi con số trong câu trả lời phải có trong đoạn trích; không đủ căn cứ thì nói rõ.',
         'quy chế đào tạo, quy trình vận hành, điều khoản hợp đồng, văn bản pháp quy.'),
        ('Bóc tách bản vẽ, bảng biểu trong PDF', 'Đọc khung tên, bảng thống kê, ghi chú tham chiếu; nối nhiều tài liệu, bỏ bản bị thay thế; kiểm tra chéo bằng quy tắc kỹ thuật; mỗi giá trị có nguồn (tệp, trang, vị trí); xuất Excel theo mẫu sẵn có.',
         'bản vẽ thiết bị, dự toán, bảng khối lượng, báo cáo tài chính dạng PDF.'),
        ('Số hóa biểu mẫu từ ảnh chụp', 'Làm thẳng, tăng tương phản ảnh cũ; OCR theo vùng biểu mẫu; sửa lỗi gõ tiếng Việt khi chắc chắn; kiểm tra logic giấy tờ; liên kết với hồ sơ đã có. Dữ liệu cá nhân chỉ xử lý bằng mô hình nội bộ.',
         'phiếu đăng ký dịch vụ, tờ khai, phiếu khảo sát, hồ sơ nhân sự.'),
        ('Tra cứu xuyên nhiều hồ sơ', 'Dựng đồ thị tri thức nối đơn vị, người, dự án, mã hiệu từ hồ sơ; tìm kiếm không bỏ sót mã chính xác; tự tìm lại hoặc viết lại truy vấn khi kết quả chưa đủ.',
         '“Đơn vị này còn tham gia dự án nào khác?”, “Ai ký cả hai biên bản?”.'),
        ]) +
        '<h3 class="kb-group">Số liệu và báo cáo</h3>' + nang_luc([
        ('Trả lời câu hỏi động theo ngữ cảnh', 'Không có câu trả lời soạn sẵn: với mỗi câu hỏi, agent hiểu ai đang hỏi, phạm vi phụ trách, lịch sử hội thoại, rồi tự dựng cách giải (truy vấn, tính toán, tra tài liệu), kiểm kết quả và trả lời bằng con số, bảng, biểu đồ hay trích dẫn tùy câu hỏi. Dữ liệu thật không đi qua mô hình.',
         'tỷ lệ tốt nghiệp theo khóa, doanh thu theo vùng, chiều dài cống theo phường.'),
        ('Phân tích nhiều bước có tự phản biện', 'Truy vấn kế tiếp nhau với giới hạn vòng lặp, thời gian và ngân sách; trước khi kết luận tự kiểm tra trạng thái dữ liệu (chính thức hay đề xuất) và phạm vi quyền; nêu rõ phần còn thiếu.',
         'nguyên nhân chậm tiến độ, điểm nghẽn tuyển sinh, khu vực cần ưu tiên đầu tư.'),
        ('Lập phương án theo ràng buộc', 'Đưa ra nhiều phương án theo các tiêu chí khác nhau; ràng buộc ngân sách, định mức kiểm bằng mã, không bằng mô hình; phương án vượt ràng buộc bị loại kèm lý do.',
         'phân bổ kinh phí sửa chữa, kế hoạch mua sắm, phân bổ giờ giảng.'),
        ('Báo cáo tổng hợp nhiều nguồn', 'Gọi song song các nguồn độc lập, kiểm quyền trước khi gọi; xử lý mâu thuẫn bằng quy tắc (bản chính thức hơn bản đề xuất, CSDL hơn bảng Excel cũ); gắn cờ chỗ lệch.',
         'báo cáo một đơn vị, một dự án, một khách hàng lớn.'),
        ('Báo cáo định kỳ tự chấm', 'Một agent soạn, một agent khác chấm theo tiêu chí: số liệu khớp nguồn (kiểm bằng mã), trích dẫn, văn phong hành chính, độ dài; viết lại tối đa hai lượt. Trợ lý nhớ phạm vi phụ trách, chu kỳ, đơn vị trình bày.',
         'báo cáo tuần gửi lãnh đạo, báo cáo tháng, quý.'),
        ('Theo dõi hồ sơ quá hạn', 'Truy vấn dữ liệu công việc qua API chỉ đọc, đối chiếu biên bản, giải trình; tổng hợp theo đơn vị, nguyên nhân chậm; ghi kỳ báo cáo, thời điểm lấy dữ liệu và đường dẫn hồ sơ nguồn.',
         'hồ sơ một cửa quá hạn, việc sửa chữa chưa đóng, đề tài chậm nghiệm thu.'),
        ]) +
        '<h3 class="kb-group">Quy trình, vận hành và an toàn dữ liệu</h3>' + nang_luc([
        ('Rà soát dữ liệu và hàng chờ duyệt', 'Phát hiện lỗi trong lô dữ liệu, đề xuất giá trị đúng kèm căn cứ; thao tác ghi tạm dừng vào hàng chờ; khởi động lại dịch vụ vẫn tiếp tục đúng chỗ; lịch sử ai duyệt, lúc nào, giá trị cũ và mới.',
         'lô nhập danh sách sinh viên, danh mục tài sản, dữ liệu khách hàng.'),
        ('Tự động theo sự kiện', 'Tài liệu mới, đồng bộ dữ liệu xong, cảm biến vượt ngưỡng: hàng đợi gọi quy trình cố định; sự kiện trùng chỉ xử lý một lần; lỗi thử lại rồi vào hàng lỗi để xem và chạy lại.',
         'hồ sơ mới cần trích xuất, cảnh báo thiết bị, hạn hợp đồng sắp tới.'),
        ('Hỗ trợ xử lý sự cố', 'Trích thông tin báo cáo sự cố; tra hồ sơ tài sản, lịch sử sửa chữa; nêu thông tin còn thiếu, giả thuyết nguyên nhân có dẫn chứng; soạn phiếu, lệnh công việc dự thảo; gom hồ sơ đóng việc.',
         'hỏng thiết bị phòng thí nghiệm, sự cố hạ tầng, khiếu nại khách hàng.'),
        ('So sánh báo giá và hồ sơ chào hàng', 'Đối chiếu yêu cầu kỹ thuật với hồ sơ chào hàng; theo dõi thời hạn hợp đồng, bảo hành; lập bảng so sánh, danh sách hồ sơ thiếu. Không chọn nhà thầu, không phê duyệt chi phí.',
         'mua sắm thiết bị, vật tư, dịch vụ.'),
        ('Hỏi nhanh qua tin nhắn', 'Hỏi trợ lý trong Microsoft Teams, Telegram hoặc Slack. Kênh nhắn tin chỉ là lớp vỏ, gọi vào cùng một agent với cùng quyền; việc cần duyệt vẫn về hàng chờ trên WebDoc.',
         'cán bộ đi công tác, đội hiện trường, ca trực.'),
        ('Bảo vệ dữ liệu hạn chế', 'Câu hỏi chạm tới dữ liệu hạn chế chỉ chạy với người đủ quyền đã xác thực hai lớp, chỉ dùng mô hình nội bộ, không lưu đệm, che trước khi ghi nhật ký; người khác nhận thông báo từ chối kèm lý do.',
         'thông tin cá nhân người học, khách hàng; tọa độ công trình; hồ sơ nhân sự.'),
        ]), id='nang-luc')

    body += section(f'''<div class="split split--media"><div>{head('Hỏi bằng tiếng Việt, trả lời kèm tài liệu gốc')}
<ul class="rows"><li><div><h3>Một kho tập trung</h3></div><div><p>Danh mục, phiên bản, lịch sử thay đổi, thùng rác khôi phục.</p></div></li>
<li><div><h3>Tìm nhanh, tìm đúng</h3></div><div><p>Theo metadata, toàn văn (kể cả bản scan đã OCR), biểu thức AND / OR / NOT và theo ngữ nghĩa câu hỏi.</p></div></li>
<li><div><h3>Đúng người, đúng quyền</h3></div><div><p>Phân quyền theo vai trò (RBAC) và theo phạm vi dữ liệu, đơn vị (ABAC); phạm vi tài liệu Riêng tư, Phòng ban, Công khai.</p></div></li></ul></div>
<figure class="figure"><img src="assets/img/webdoc-hoi-dap.webp" width="1600" height="770" loading="lazy" alt="Người dùng hỏi về quy định đào tạo tiến sĩ, WebDoc Genadata trả về hai tài liệu với trích đoạn nội dung liên quan."><figcaption>Hỏi đáp trên kho tài liệu của một trường đại học. Thông tin cá nhân trong ảnh đã được che.</figcaption></figure></div>''', mist=True)

    ba = [('Hiểu ngữ cảnh trước khi trả lời', 'Ai đang hỏi, vai trò, đơn vị và phạm vi phụ trách, quyền đang có, lịch sử hội thoại, kỳ báo cáo và đơn vị trình bày quen dùng. Cùng một câu hỏi, mỗi người nhận câu trả lời đúng phạm vi của mình.'),
          ('Dựng cách giải cho từng câu', 'Không có kho câu trả lời soạn sẵn. Mỗi câu được lập kế hoạch riêng: lấy dữ liệu nào, tính gì, tra tài liệu nào. Câu hỏi chưa từng gặp vẫn trả lời được; phép tính do máy chạy, không để mô hình đoán số.'),
          ('Hình thức theo nhu cầu', 'Một con số, một bảng, một biểu đồ, một đoạn trích có nguồn hay một báo cáo ngắn, tùy câu hỏi và kênh hỏi. Câu mơ hồ thì hỏi lại; thiếu căn cứ thì nói rõ, không bịa.'),
          ('Kiểm trước khi trả', 'Một bước kiểm tra độc lập đối chiếu đơn vị, tổng, phạm vi lọc và nguồn; chưa đạt thì tự sửa, tối đa 3 lượt. Mọi bước tính chạy trong vùng xử lý biệt lập, giới hạn tài nguyên, không có mạng.'),
          ('Tài liệu là dữ liệu, không phải lệnh', 'Nội dung tài liệu được quét chỉ dẫn chèn và bọc riêng; một văn bản có câu “hãy gửi dữ liệu ra ngoài” không làm agent làm theo.'),
          ('Minh bạch từng bước', 'Kế hoạch, bước tính, kết quả, lý do bị chặn hiện trong khung “Các bước xử lý” và ghi vào lịch sử khai thác WebDoc. Người dùng không phải tin lời mô hình.')]
    vd = [('Lãnh đạo, trên WebDoc', 'Tổng hợp toàn tổ chức, so với tuần trước, nêu ba đơn vị chậm nhất kèm nguyên nhân và biểu đồ.'),
          ('Trưởng phòng', 'Chỉ hồ sơ của phòng mình, danh sách việc sắp quá hạn theo người phụ trách.'),
          ('Chuyên viên', 'Chỉ việc của chính mình, việc nào cần làm trước, văn bản nguồn liên quan.'),
          ('Qua Teams hoặc Telegram', 'Ba dòng ngắn và đường dẫn mở báo cáo đầy đủ trên WebDoc.')]
    body += section(head('Cơ chế trả lời câu hỏi động theo ngữ cảnh', 'Câu trả lời không lấy từ kho soạn sẵn mà được dựng cho từng câu hỏi, từng người hỏi. Mô hình AI chỉ đề xuất; mọi việc có hệ quả – quyết định quyền, lấy dữ liệu, chạy bước tính, kiểm đầu ra – do mã tất định làm, không nằm trong lời nhắc.') +
        '<figure class="figure"><img src="assets/img/webdoc-luong-cau-hoi.svg" width="1200" height="600" loading="lazy" alt="Sơ đồ: câu hỏi qua các bước hiểu ý định, lập kế hoạch, dựng cách tính, kiểm tra, trình bày ở lớp mô hình; xác thực, cổng dữ liệu, vùng xử lý biệt lập, kiểm tra đầu ra, nhật ký ở lớp mã tất định; dữ liệu thật đi thẳng từ cổng dữ liệu vào vùng xử lý."></figure>' +
        '<div class="grid g3" style="margin-top:32px">' + ''.join(f'<div><h3 style="font-size:var(--step-1)">{t}</h3><p>{d}</p></div>' for t, d in ba) + '</div>' +
        '<h3 class="kb-group" style="margin-top:44px">Cùng một câu hỏi, câu trả lời theo người hỏi</h3>' +
        '<p class="lead-sm">“Tình hình xử lý hồ sơ tuần này thế nào?”</p>' +
        '<div class="table-wrap"><table class="tbl"><thead><tr><th>Người hỏi</th><th>Câu trả lời được dựng</th></tr></thead><tbody>' +
        ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td></tr>' for a, b in vd) + '</tbody></table></div>', id='kien-truc')

    def bang(cols, rows_):
        return ('<div class="table-wrap"><table class="tbl"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr></thead><tbody>'
                + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows_) + '</tbody></table></div>')
    def vet(lines):
        return '<ol class="trace">' + ''.join(f'<li><span>{a}</span>{b}</li>' for a, b in lines) + '</ol>'
    body += section(head('Phân tích chuyên sâu: ABAC, định tuyến tự động, trích rút metadata', 'Ba cơ chế quyết định WebDoc AI có an toàn và dùng được hay không: ai được thấy gì, yêu cầu đi đường nào, và tài liệu biến thành dữ liệu có cấu trúc ra sao.') +

        '<h3 class="kb-group" id="abac">1. ABAC – phân quyền theo thuộc tính</h3>'
        '<div class="narrow"><p>RBAC trả lời câu hỏi “vai trò này được làm hành động gì”: Quản trị viên, Quản lý tổ chức, Thành viên. Nhưng hai cán bộ cùng vai trò Thành viên vẫn phải thấy dữ liệu khác nhau: người ở phòng Kỹ thuật không đọc hồ sơ nhân sự, người phụ trách địa bàn A không thấy số liệu địa bàn B. ABAC (Attribute-Based Access Control) bổ sung lớp đó: quyết định dựa trên thuộc tính của <strong>người dùng</strong>, của <strong>dữ liệu</strong>, của <strong>môi trường</strong> và <strong>hành động</strong>.</p>'
        '<p>Trong WebDoc, quyết định nằm ở một điểm quyết định chính sách (PDP) viết bằng mã tất định; điểm thực thi (PEP) là Data Gateway đứng trước mọi nguồn dữ liệu. Mô hình AI không bao giờ quyết định quyền: nó chỉ gửi yêu cầu có cấu trúc (bảng, cột, bộ lọc trong danh sách cho phép), không viết SQL tự do.</p></div>' +
        bang(['Nhóm thuộc tính', 'Thuộc tính', 'Dùng để'], [
            ['<strong>Người dùng</strong>', 'Vai trò, tổ chức, phòng ban, dự án tham gia, địa bàn phụ trách, quyền bổ sung (xem bản ghi Đề xuất, xuất kết quả, bảng khách hàng), quyền dữ liệu hạn chế, đã xác thực hai lớp hay chưa', 'Xác định phạm vi được thấy'],
            ['<strong>Dữ liệu</strong>', 'Tổ chức sở hữu, phòng ban, phạm vi Riêng tư / Phòng ban / Công khai, dự án, địa bàn, chế độ khai thác (thường / hạn chế), trạng thái vòng đời (Đề xuất / Chính thức), mức nhạy cảm từng cột (hạn chế, cá nhân)', 'Lọc hàng, che cột'],
            ['<strong>Môi trường</strong>', 'Kênh truy cập (mạng nội bộ / Internet), cấu hình cho phép dữ liệu hạn chế, yêu cầu xác thực hai lớp', 'Siết quyền theo bối cảnh'],
            ['<strong>Hành động</strong>', 'Tra cứu, phân tích, chạy mã, xuất kết quả, xem mọi tổ chức', 'Đối chiếu với RBAC trước'],
        ]) +
        '<div class="grid g2" style="margin-top:8px">'
        '<div><h4 class="sub">Quy tắc lọc hàng</h4><ul class="list">'
        '<li>Chỉ dữ liệu cùng tổ chức, trừ quản trị viên có quyền xem mọi tổ chức.</li>'
        '<li>Thành viên thấy: tài liệu Công khai; tài liệu Phòng ban của phòng mình; tài liệu Riêng tư do chính mình tải lên; tài liệu của dự án mình tham gia.</li>'
        '<li>Quản lý tổ chức thấy toàn tổ chức, nhưng tài liệu Riêng tư vẫn chỉ người tải lên xem được.</li>'
        '<li>Người gắn địa bàn chỉ thấy dữ liệu địa bàn đó.</li>'
        '<li>Bản ghi chưa Chính thức chỉ hiện với người có quyền xem bản Đề xuất.</li>'
        '<li>Bản ghi chế độ khai thác hạn chế bị bỏ nếu người dùng chưa đủ điều kiện.</li></ul></div>'
        '<div><h4 class="sub">Quy tắc che cột và dữ liệu hạn chế</h4><ul class="list">'
        '<li>Cột hạn chế (tọa độ, vị trí van…) chỉ mở khi: môi trường cho phép, tài khoản được cấp quyền dữ liệu hạn chế, và đã xác thực hai lớp.</li>'
        '<li>Cột cá nhân (số điện thoại, số định danh, địa chỉ) bị che với mọi vai trò trừ quản trị viên.</li>'
        '<li>Dữ liệu hạn chế chỉ được xử lý bằng mô hình nội bộ, không lưu đệm, che trước khi ghi nhật ký.</li>'
        '<li>Kết quả cuối được kiểm lại lần nữa (DLP) để không lọt cột bị che.</li></ul></div></div>'
        '<div class="narrow"><p style="margin-top:16px"><strong>Lọc hai lần, quyền đổi là có hiệu lực ngay.</strong> Người dùng đăng nhập WebDoc; WebDoc ký một JWT hạn 5 phút mang vai trò, tổ chức, phòng ban, địa bàn, quyền và trạng thái xác thực hai lớp. Dịch vụ AI gọi ngược API của WebDoc bằng chính JWT đó (WebDoc lọc lần 1), rồi Data Gateway lọc lần 2. Đổi quyền trên WebDoc có tác dụng từ câu hỏi kế tiếp, không phải sửa gì ở phần AI. Trình duyệt không bao giờ tự gửi quyền.</p>'
        '<p><strong>Mỗi quyết định có lý do.</strong> PDP trả về: cho hay không, bộ lọc hàng, danh sách cột bị che và các câu lý do, hiển thị trong khung “Các bước xử lý” và ghi vào lịch sử khai thác.</p></div>' +
        vet([('Người hỏi', 'Quản lý tổ chức, đã xác thực hai lớp, quyền: phân tích, chạy mã'),
             ('Câu hỏi', '“Tổng chiều dài cống từ D600 theo phường và vật liệu, chỉ dữ liệu Chính thức”'),
             ('RBAC', 'vai trò Quản lý tổ chức có quyền “phân tích” → cho phép'),
             ('ABAC', 'phạm vi toàn tổ chức; 0 cột hạn chế được yêu cầu; chỉ bản ghi Chính thức'),
             ('Gateway', '93 dòng đi thẳng vào vùng xử lý biệt lập; mô hình không thấy giá trị dòng'),
             ('Kết quả', '9 378,5 m, 93 đoạn; cao nhất 2 024,1 m'),
             ('Người khác hỏi', 'Thành viên phụ trách một phường, cùng câu hỏi, cùng đoạn mã → 1 008,8 m, 10 đoạn: khác nhau chỉ ở bộ lọc Gateway áp theo thuộc tính')]) +
        '<p class="note-sm">Ví dụ trên chạy với dữ liệu mô phỏng.</p>' +

        '<h3 class="kb-group" id="dinh-tuyen" style="margin-top:56px">2. Định tuyến tự động – bốn tầng quyết định</h3>'
        '<div class="narrow"><p>“Định tuyến” trong WebDoc không phải một hộp đen chọn ngẫu nhiên. Mỗi yêu cầu đi qua bốn quyết định nối tiếp; tầng nào có hệ quả về quyền, dữ liệu hay chi phí thì luật bằng mã quyết định trước, mô hình chỉ phân loại phần còn lại.</p></div>' +
        bang(['Tầng', 'Câu hỏi định tuyến', 'Ai quyết định', 'Kết quả'], [
            ['<strong>1. Ý định</strong>', 'Đây là loại yêu cầu gì?', 'Router (mô hình) phân loại; câu mơ hồ thì hỏi lại', 'Phân tích dữ liệu · Tính toán chung không cần dữ liệu · Tìm tài liệu · Ngoài phạm vi (từ chối có lý do)'],
            ['<strong>2. Công cụ</strong>', 'Dùng công cụ nào, theo thứ tự nào?', 'Sổ đăng ký công cụ: năng lực, quyền cần, thời hạn, có chạy song song được không', 'Kiểm quyền trước khi gọi; thiếu quyền thì không gọi và ghi lý do; công cụ độc lập chạy song song; thu hồi công cụ không cần sửa mã agent'],
            ['<strong>3. Mô hình</strong>', 'Mô hình nào xử lý?', 'Luật tất định: ràng buộc dữ liệu trước, chi phí sau', 'Quy tắc không cần mô hình → mô hình nhỏ nội bộ → mô hình nhỏ đám mây → mô hình lớn; dữ liệu hạn chế luôn ở mô hình nội bộ'],
            ['<strong>4. Công việc</strong>', 'Hồ sơ này giao cho ai?', 'Agent đề xuất theo quy tắc tổ chức; người có thẩm quyền xác nhận', 'Phòng ban, người phụ trách, hạn xử lý; theo dõi trạng thái, nhắc khi sắp đến hạn'],
        ]) +
        '<div class="grid g2" style="margin-top:8px">'
        '<div><h4 class="sub">Luật chọn mô hình</h4><pre class="code">def chon_mo_hinh(cau_hoi, ngu_canh):\n    # ràng buộc dữ liệu luôn thắng chi phí\n    if ngu_canh.co_du_lieu_han_che:\n        return "noi_bo"          # không bao giờ ra đám mây\n    diem = 0.4 * (so_buoc_uoc_tinh(cau_hoi) &gt; 2) \\\n         + 0.4 * can_tinh_toan(cau_hoi) \\\n         + 0.2 * (len(cau_hoi) &gt; 200)\n    return "lon" if diem &gt;= 0.5 else "nho_noi_bo"</pre></div>'
        '<div><h4 class="sub">Cơ chế đi kèm</h4><ul class="list">'
        '<li><strong>Nâng cấp một lần:</strong> mô hình nhỏ trả lời mà bước kiểm tra (Critic) không chấp nhận thì chuyển lên mô hình lớn, không lặp vô hạn.</li>'
        '<li><strong>Dừng sớm</strong> khi đủ độ tin cậy; ngân sách token theo loại tác vụ.</li>'
        '<li><strong>Bộ nhớ đệm ngữ nghĩa:</strong> khóa gồm câu hỏi, phạm vi quyền và phiên bản dữ liệu, nên hai người khác quyền không dùng chung kết quả; đồng bộ dữ liệu xong thì hủy đệm.</li>'
        '<li><strong>Đo được:</strong> mỗi quyết định ghi mô hình, token, chi phí, độ trễ; bảng giá đặt trong cấu hình; so với cơ sở “luôn dùng mô hình lớn” trên bộ câu chuẩn, phân tích từng câu sai do định tuyến.</li>'
        '<li><strong>Kênh chỉ là lớp vỏ:</strong> hỏi từ WebDoc, Teams hay Telegram đều vào cùng một agent, cùng quyền.</li></ul></div></div>' +
        vet([('Câu hỏi', '“Tháng nào năm 2025 tiêu thụ nước cao nhất, so với trung bình?”'),
             ('Ý định', 'phân tích dữ liệu'), ('Công cụ', 'bảng tiêu thụ nước, quyền “phân tích” có → gọi'),
             ('Mô hình', 'không chạm dữ liệu hạn chế; nhiều bước, cần tính toán → mô hình lớn dựng cách tính, dữ liệu vẫn chỉ vào vùng xử lý biệt lập'),
             ('Câu khác', '“Tọa độ van tuyến X?” → dữ liệu hạn chế → mô hình nội bộ; tài khoản chưa xác thực hai lớp → từ chối có lý do')]) +

        '<h3 class="kb-group" id="metadata" style="margin-top:56px">3. Trích rút metadata – từ tệp đến dữ liệu có cấu trúc</h3>'
        '<div class="narrow"><p>Metadata là các trường mô tả một tài liệu: số hiệu, ngày ban hành, cơ quan, loại, tác giả, cấp độ mật… Có metadata đúng thì mới tìm theo trường, thống kê, phân quyền theo thuộc tính và cho agent trích dẫn chính xác. WebDoc trích metadata qua một đường ống có kiểm tra ở mỗi bước; mô hình AI chỉ làm phần khó (đọc ngữ cảnh, tách thuộc tính), còn quyết định đúng/sai do quy tắc.</p></div>' +
        '<ol class="steps" style="max-width:860px">'
        '<li><h3>Nạp và kiểm trùng</h3><p>Nhận tệp tải lên, trang web, CSDL, API. Tính mã băm: trùng tệp thì bỏ qua; trùng số hiệu khác phiên bản thì giữ cả hai, đánh dấu bản cũ. Nạp lại cùng lô không tạo bản ghi mới.</p></li>'
        '<li><h3>Lấy văn bản</h3><p>PDF có lớp chữ thì đọc trực tiếp kèm vị trí; trang không có chữ thì OCR tiếng Việt. Ảnh chụp mờ, nghiêng được chỉnh phối cảnh, làm thẳng, tăng tương phản; đo độ nét trước và sau, dưới ngưỡng thì bắt buộc người đối chiếu. Ảnh gốc luôn được giữ.</p></li>'
        '<li><h3>Nhận loại tài liệu</h3><p>Công văn, hợp đồng, biên bản, hồ sơ hoàn công, bản vẽ, phiếu đăng ký… Mỗi loại có một mẫu trường riêng.</p></li>'
        '<li><h3>Trích theo mẫu có kiểu</h3><p>Mô hình trả về đúng schema của loại đó; mỗi trường lưu giá trị thô, giá trị chuẩn hóa, độ tin cậy và nguồn (tệp, trang, vị trí). Lỗi phân tích hoặc sai schema thì gửi lại kèm thông báo lỗi, tối đa 3 lần, ghi nhật ký.</p></li>'
        '<li><h3>Chuẩn hóa</h3><p>Ngày về dd/mm/yyyy; Unicode NFC; từ điển đồng nghĩa (Van cửa = Van cổng; D400 = DN 400); trường số sửa O→0, l→1 và gắn cờ; sửa lỗi gõ tiếng Việt chỉ khi chắc chắn, không tự thêm dấu cho tên không dấu; trường thuộc danh mục so khớp với danh mục.</p></li>'
        '<li><h3>Kiểm tra bằng mã</h3><p>Giá trị phải nằm trong danh mục; ngày không ở tương lai; mã tham chiếu phải có trong CSDL; số liệu lệch CSDL quá 20% thì gắn cờ; kiểm tra chéo giữa các trường (ví dụ biến tần không nhỏ hơn động cơ).</p></li>'
        '<li><h3>Người kiểm tra, rồi mới ghi</h3><p>Độ tin cậy thấp (dưới 0,7) hoặc có cảnh báo thì vào hàng chờ: ảnh bên trái, trường bên phải; bấm một giá trị mở đúng chỗ trên tài liệu. Chỉ bản ghi đã duyệt mới vào CSDL và xuất Excel theo mẫu; mọi sửa đổi ghi trước/sau.</p></li></ol>' +
        bang(['Loại tài liệu', 'Trường trích rút điển hình'], [
            ['Công văn, văn bản hành chính', 'Số hiệu, ngày ban hành, cơ quan ban hành, loại văn bản, trích yếu, người ký, cấp độ mật, nơi nhận, hạn xử lý'],
            ['Hợp đồng, hồ sơ mua sắm', 'Số hợp đồng, các bên, giá trị, thời hạn, bảo hành, điều khoản thanh toán, danh mục hàng hóa'],
            ['Hồ sơ hoàn công, nghiệm thu', 'Công trình, tuyến, mã đoạn, đường kính, vật liệu, chiều dài, năm hoàn thành, đơn vị thi công, giám sát'],
            ['Bản vẽ kỹ thuật', 'Số hiệu, tên, phiên bản, công trình (khung tên); bảng thống kê: ký hiệu, tên, thông số, đơn vị, số lượng, tham chiếu bản vẽ khác'],
            ['Biểu mẫu, phiếu', 'Họ tên, ngày sinh, số định danh (kiểm tra logic), địa chỉ, số điện thoại, nội dung đăng ký; dữ liệu cá nhân chỉ xử lý bằng mô hình nội bộ'],
        ]) +
        '<p class="note-sm">Kết quả kiểm thử trên bộ hồ sơ mô phỏng: hồ sơ hoàn công đủ 6/6 trường; mục tiêu ≥ 95% trường đúng và 100% đầu ra qua được schema. Tìm theo metadata đúng 100% trên 2 000 tệp.</p>',
        mist=True, id='chuyen-sau')

    body += section(head('Dữ liệu của tổ chức ở lại trong tổ chức', 'Phân loại từng tập dữ liệu, từng cột theo ba mức; quyết định đi đâu theo mức, rồi mới tới chi phí.') +
        '<div class="table-wrap"><table class="tbl"><thead><tr><th>Mức</th><th>Ví dụ</th><th>Xử lý ở đâu</th><th>Gửi ra ngoài</th></tr></thead><tbody>'
        '<tr><td><strong>Công khai, mô phỏng</strong></td><td>Dữ liệu kiểm thử, tài liệu công khai</td><td>Mọi nơi</td><td>Được</td></tr>'
        '<tr><td><strong>Nội bộ</strong></td><td>Hồ sơ chuyên môn, hợp đồng, CSDL nghiệp vụ</td><td>Máy chủ nội bộ, mô hình chạy nội bộ</td><td>Không; chỉ tên bảng, tên cột và câu hỏi đã che khi cấu hình cho phép</td></tr>'
        '<tr><td><strong>Hạn chế</strong></td><td>Thông tin cá nhân, giấy tờ tùy thân, vị trí công trình trọng yếu</td><td>Chỉ mô hình nội bộ, chỉ người có quyền</td><td>Không, kể cả dạng mẫu hay rút gọn</td></tr>'
        '</tbody></table></div>' + rows([
            ('Định tuyến theo ràng buộc dữ liệu', '<p>Câu đơn giản dùng quy tắc, không cần mô hình; câu liên quan dữ liệu hạn chế luôn chạy mô hình nội bộ; mô hình lớn chỉ dùng khi cần. Ghi chi phí, token, mô hình cho từng quyết định.</p>'),
            ('Che dữ liệu cá nhân', '<p>Số điện thoại, số định danh, tọa độ được thay bằng mã trước khi vào nhật ký hay ra khỏi vùng nội bộ; chỉ người đủ quyền khôi phục được.</p>'),
            ('Bộ nhớ có kiểm soát', '<p>Trợ lý nhớ theo từng người; người dùng xem, sửa, xóa được ký ức. Bị thu hồi quyền ở đơn vị nào thì ký ức về đơn vị đó không còn tác dụng.</p>'),
        ]))

    body += section(head('Kỹ thuật AI Agent và RAG bên trong', 'Framework, lời nhắc, cách ghép công cụ có thể thay liên tục khi công nghệ đổi. Thứ giữ lại lâu dài là bộ chấm điểm do con người thiết kế: câu hỏi, đáp án đã xác nhận, ca bẫy, ca an toàn. Mọi kỹ thuật dưới đây được đo trên bộ chấm đó trước khi đưa vào dùng.') +
        '<h3 class="kb-group">Truy xuất và tri thức</h3>' + nang_luc([
        ('Tìm kiếm lai và xếp hạng lại', 'Kết hợp tìm theo từ khóa (BM25, bộ tách từ tiếng Việt giữ nguyên mã kỹ thuật) với tìm theo nghĩa (vector, mô hình nhúng đa ngữ); hợp nhất bằng Reciprocal Rank Fusion; mô hình cross-encoder chạy nội bộ xếp hạng lại 50 kết quả đầu lấy 5. Lọc quyền hai lần: trước khi truy xuất và trước khi đưa vào ngữ cảnh. Đo Recall@5, nDCG@10, độ trễ p95.',
         'PostgreSQL, pgvector, ParadeDB / OpenSearch, bge-reranker-v2-m3', 'Công cụ'),
        ('Đồ thị tri thức (GraphRAG)', 'Trích thực thể (dự án, gói thầu, tổ chức, người, văn bản, mã hiệu) và quan hệ (giám sát, thi công, ký, nghiệm thu, bàn giao) từ nhiều hồ sơ; hợp nhất tên viết khác nhau của cùng một đơn vị; mỗi cạnh giữ nguồn. Câu hỏi được dịch thành truy vấn đồ thị, kiểm tra chỉ đọc và giới hạn độ sâu; câu trả lời kèm đường đi và nguồn.',
         'Neo4j, Cypher chỉ đọc, Microsoft GraphRAG / LightRAG', 'Công cụ'),
        ('RAG tự đánh giá và sửa lỗi', 'Đồ thị trạng thái rõ ràng: truy xuất → chấm từng đoạn → viết lại truy vấn (mở rộng tên đầy đủ, đồng nghĩa nghiệp vụ, tối đa 2 lần) → sinh câu trả lời → kiểm bám nguồn bằng mã → trả lời hoặc từ chối. Nguồn OCR kém không làm căn cứ duy nhất; nguồn tự mâu thuẫn thì cảnh báo. Mục tiêu: không câu nào sai mà vẫn tự tin trên bộ câu bẫy.',
         'LangGraph, OpenAI Agents SDK guardrail', 'Công cụ'),
        ('Lắp ráp ngữ cảnh động', 'Middleware chạy trước mỗi lượt gọi mô hình, đếm token bằng tokenizer của mô hình đang dùng, chia ngân sách: lời nhắc và quyền ≤ 10%, công cụ ≤ 15%, tài liệu ≤ 50%, lịch sử ≤ 20%, dự phòng đầu ra ≥ 10%. Không bao giờ bỏ quy tắc an toàn, phạm vi quyền, câu hỏi hiện tại; chỉ nạp công cụ hợp ý định; không cắt giữa bảng; tóm tắt lịch sử cũ; ghi báo cáo ngân sách mỗi lượt.',
         'Middleware Python trước Agent SDK, tokenizer của mô hình', 'Công cụ'),
        ], hai_cot=True) +
        '<h3 class="kb-group">Agent, bộ nhớ và giao thức</h3>' + nang_luc([
        ('MCP server và client tự viết', 'Hiện thực JSON-RPC 2.0 theo Model Context Protocol (initialize, tools/list, tools/call, resources/list, resources/read) qua stdio và HTTP, mã lỗi chuẩn. Công cụ có inputSchema chặt, tham số theo danh mục, truy vấn tham số hóa; vai trò CSDL chỉ được SELECT trên view; giới hạn số dòng, thời gian; xác thực bằng JWT của WebDoc.',
         'Python asyncio, psycopg, MCP Inspector', 'Công cụ'),
        ('Bộ nhớ ba tầng có hạn dùng', 'Working (trong tác vụ, xóa khi xong), episodic (theo phiên, nén tóm tắt), semantic (ký ức dài hạn dạng vector). Mỗi tầng có thời hạn sống, mỗi người có trần ký ức; điểm hữu ích = tần suất dùng × độ mới × phản hồi, thấp thì loại trước hạn. Ký ức mâu thuẫn giữ bản mới; lệnh “quên” xóa ở cả ba tầng; nhắc lại vẫn kiểm quyền hiện tại.',
         'Redis (TTL), PostgreSQL, pgvector; Mem0 / Letta tự host', 'Công cụ'),
        ('Nhóm agent có kiểu dữ liệu chặt', 'Researcher tìm bảng, cột, tài liệu → ResearchBrief; Coder viết và chạy mã trong vùng xử lý biệt lập → CodeArtifact; Reviewer kiểm bằng mã → ReviewVerdict. Mỗi lần bàn giao là một mô hình Pydantic có phiên bản; văn bản tự do bị từ chối; tối đa 3 vòng sửa. Luôn chạy đối chứng với một agent; chỉ giữ nhóm agent khi tốt hơn đủ bù chi phí và độ trễ.',
         'OpenAI Agents SDK (output_type), LangGraph, Microsoft Agent Framework', 'Công cụ'),
        ('Đầu ra có cấu trúc và phong bì thông điệp', 'Mỗi loại hồ sơ có schema riêng; lỗi phân tích hoặc lỗi xác thực thì gửi lại kèm thông báo lỗi, tối đa 3 lần. Mọi thông điệp giữa WebDoc, agent, hàng đợi, công cụ dùng một phong bì chung: mã thông điệp, mã tác vụ, mã truy vết, tham chiếu bằng chứng, phạm vi quyền, khóa chống xử lý trùng.',
         'Pydantic, JSON Schema, Redis Streams / RabbitMQ', 'Công cụ'),
        ], hai_cot=True) +
        '<h3 class="kb-group">An toàn, chi phí và chất lượng</h3>' + nang_luc([
        ('Proxy bảo mật và dữ liệu cá nhân', 'Phát hiện thông tin cá nhân tiếng Việt (họ tên, số điện thoại, số định danh, địa chỉ, tọa độ) bằng quy tắc và nhận dạng thực thể; thay bằng mã dạng &lt;PERSON_uuid&gt; trước khi ra mô hình đám mây hay vào nhật ký; bảng ánh xạ ở kho nội bộ có kiểm toán. Quét nội dung truyền giữa các agent: câu lệnh nằm trong dữ liệu được gắn nhãn dữ liệu, không thực thi.',
         'Microsoft Presidio, bộ nhận dạng tiếng Việt (regex, underthesea)', 'Công cụ'),
        ('Bộ nhớ đệm ngữ nghĩa và cổng định tuyến', 'Khóa đệm gồm nhúng câu hỏi, phạm vi quyền và phiên bản dữ liệu nguồn, nên hai người khác quyền không dùng chung kết quả; câu chạm dữ liệu hạn chế không lưu đệm; đồng bộ dữ liệu xong thì hủy đệm. Câu đơn giản đi mô hình nhỏ nội bộ (cỡ 8B), suy luận nhiều bước đi mô hình lớn; ràng buộc dữ liệu luôn thắng chi phí.',
         'LiteLLM, Redis vector / pgvector, Ollama, vLLM', 'Công cụ'),
        ('Kiểm thử hành trình agent trong CI', 'Mỗi ca kiểm thử có một đồ thị chuẩn: bước bắt buộc, thứ tự, bước được thay thế, bước cấm, giới hạn vòng. So vết chạy với đồ thị chuẩn; thay đổi lời nhắc, kỹ năng, công cụ mà làm thiếu bước kiểm quyền thì CI báo đỏ và không cho gộp; chỉ đổi văn phong thì vẫn xanh.',
         'GitHub Actions, pytest, OpenTelemetry, LangSmith / Arize Phoenix', 'Công cụ'),
        ('Harness tự tối ưu, con người giữ bộ chấm', 'Lời nhắc, kỹ năng, mô tả công cụ, quy tắc định tuyến, ngân sách ngữ cảnh được tách thành tệp cấu hình đọc được. Một vòng lặp AI đề xuất thay đổi; điểm chấm trên tập kiểm tra độc lập mà vòng lặp không đọc được; tập an toàn phải đạt 100%. Mỗi thay đổi có diff, lý do, điểm; tập kiểm tra được làm mới định kỳ để tránh học thuộc đề.',
         'Vòng lặp Python, mô hình nội bộ, YAML + Markdown; DSPy làm mốc so sánh', 'Công cụ'),
        ], hai_cot=True), mist=True, id='ky-thuat')

    body += section(head('Thiết kế hỗ trợ một agent hoặc nhiều agent con', 'Cùng một nền tảng chạy được cả hai cách tổ chức: một agent dùng chung với bộ kỹ năng theo nghiệp vụ, hoặc một agent điều phối giao việc cho các agent con (sub-agent) chuyên trách. Hai cách dùng chung công cụ, phân quyền, nhật ký và bộ đánh giá, nên đơn vị có thể bắt đầu gọn rồi mở rộng, và so sánh hai cách trên cùng số đo trước khi chọn.') + cards([
            ('Gọn, dễ vận hành', 'Một agent và bộ kỹ năng', 'Một lời nhắc hệ thống chung; kỹ năng nghiệp vụ (văn thư, kỹ thuật, vật tư, báo cáo…) nạp khi cần; công cụ nhóm theo ý định người dùng, có giới hạn cứng. Phù hợp phần lớn câu hỏi hằng ngày.', None, None),
            ('Chuyên sâu, song song', 'Agent điều phối và agent con', 'Agent điều phối chia việc cho các agent con như Tìm hiểu, Tính toán, Kiểm tra, Soạn thảo; mỗi agent con có ngữ cảnh riêng, bàn giao bằng dữ liệu có cấu trúc, chạy song song khi việc độc lập. Phù hợp hồ sơ dài, báo cáo tổng hợp nhiều nguồn.', None, None),
            ('Ổn định, kiểm toán được', 'Quy trình kết hợp agent', 'Các bước có thứ tự cố định (tiếp nhận, kiểm trùng, phê duyệt, thông báo) chạy theo quy trình, có thử lại và chống xử lý trùng; agent chỉ tham gia ở bước cần hiểu nội dung.', None, None),
        ]) + '<div style="margin-top:28px"></div>' + rows([
            ('Chuyển đổi bằng cấu hình', '<p>Bật hay tắt agent con, thêm kỹ năng, đổi mô hình cho từng vai đều nằm trong cấu hình; không phải viết lại mã nghiệp vụ.</p>'),
            ('Quyết định bằng số đo', '<p>Mỗi cách tổ chức chạy trên cùng bộ câu hỏi chuẩn: độ đúng, thời gian, chi phí, số lần vượt quyền. Agent con được giữ ở nghiệp vụ nào cho kết quả tốt hơn đủ bù chi phí và độ trễ.</p>'),
        ]) + '<h3 style="margin:36px 0 8px">Vận hành như một hệ thống thật</h3>' + rows([
            ('Giám sát', '<p>Truy vết từng bước (agent, công cụ, bước tính toán, mô hình); bảng theo dõi độ trễ, chi phí theo ngày, người dùng, dự án; tỷ lệ lỗi; cảnh báo vòng lặp vượt ngưỡng, lỗi liên tiếp, chi phí đột biến.</p>'),
            ('Phát hành an toàn', '<p>Phiên bản lời nhắc hoặc mô hình mới nhận một phần nhỏ lưu lượng trước; vượt ngưỡng thì tự quay về bản cũ, hoặc quay về bằng một nút.</p>'),
            ('Đánh giá liên tục', '<p>Bộ câu hỏi vàng và đáp án cho từng kỹ năng; thay đổi nào làm hỏng hành trình kiểm quyền thì không được đưa vào bản chính.</p>'),
        ]) + '<h3 style="margin:36px 0 8px">Công nghệ</h3>' + chips(['ReactJS', 'Java Spring Boot', 'Python, FastAPI', 'PostgreSQL, pgvector', 'BM25, cross-encoder', 'Elasticsearch', 'Neo4j, GraphRAG', 'Kafka, Redis Streams', 'OpenAI Agents SDK', 'Claude Agent SDK', 'Microsoft Agent Framework', 'Microsoft 365 Agents SDK', 'LangGraph', 'MCP', 'Ollama, vLLM, LiteLLM', 'Docker', 'Microsoft Presidio', 'OpenTelemetry, Arize Phoenix', 'GitHub Actions', 'Tesseract, OpenCV']))

    body += section(head('Nền tảng WebDoc có sẵn') + cards([
        ('Quản trị', 'Quản trị hệ thống', 'Người dùng, nhóm, tổ chức, phòng ban, ma trận quyền; nhật ký hoạt động; sao lưu và khôi phục.', None, None),
        ('Thu thập', 'Thu thập và lưu trữ', 'Tải văn bản, hình ảnh, PDF qua OCR tiếng Việt; kết nối CSDL, API, dữ liệu IoT; vùng dữ liệu thô và sạch; kiểm tra trùng lặp.', None, None),
        ('Tìm kiếm', 'Tìm kiếm thông minh', 'Metadata, toàn văn, cụm từ, AND / OR / NOT, theo ngữ nghĩa; kết quả kèm trích đoạn.', None, None),
        ('Khai thác', 'Khai thác và phân tích', 'Tình trạng dữ liệu, hình thức khai thác, lịch sử khai thác; thống kê và báo cáo theo thời gian; API.', None, None),
        ('Dự án', 'Không gian dự án', 'Thành viên dự án, phạm vi tài liệu Riêng tư, Phòng ban, Công khai.', None, None),
        ('GENAlytic', 'Tạo nội dung từ tài liệu', 'Ghi chú AI, tóm tắt, slide tóm tắt, tự ghi số hiệu và ngày ban hành của văn bản được dùng.', None, None),
    ]), mist=True)

    body += section(head('Lớp phân tích Big Data', 'WebDoc lo việc hằng ngày: nhập liệu, tìm nhanh, phân quyền, phản hồi trong mili giây. Khi dữ liệu tích lũy nhiều năm, nhiều đơn vị, hàng triệu đến hàng tỷ bản ghi, phần phân tích được tách sang một lớp Big Data riêng để không làm chậm người dùng. WebDoc là nguồn dữ liệu chuẩn; lớp Big Data tổng hợp, tìm xu hướng, phát hiện bất thường rồi trả kết quả về WebDoc.') +
        '<figure class="figure"><img src="assets/img/bigdata-luong.svg" width="1200" height="520" loading="lazy" alt="Sơ đồ: dữ liệu từ WebDoc (PostgreSQL, Elasticsearch) qua Sqoop, Kafka, Flume vào HDFS/Hive, Spark xử lý, Presto truy vấn, Superset hiển thị dashboard; kết quả trả về WebDoc. Bên dưới: Airflow, LDAP/Kerberos, Prometheus/Grafana, Docker Compose."></figure>' +
        '<h3 class="kb-group" style="margin-top:44px">Lớp Big Data trả lời những câu hỏi gì</h3>' + cards([
            ('Thống kê', 'Tổng hợp nhiều chiều', 'Khối lượng tài liệu theo phòng ban, loại, quý; dung lượng theo loại và cấp độ bảo mật; tốc độ tăng theo tháng; số ngày trung bình từ khi tạo đến khi hoàn thành.', None, None),
            ('An toàn', 'Bất thường và rủi ro', 'Ngày có lượt truy cập vượt ba độ lệch chuẩn; tài liệu mật bị mở dồn dập hoặc từ địa chỉ ngoài mạng nội bộ; người dùng mở tài liệu ngoài mức quyền được giao.', None, None),
            ('Khai thác', 'Sử dụng và cộng tác', 'Tài liệu được dùng nhiều nhất; tài liệu được ba phòng ban trở lên dùng lại; tài liệu sửa nhiều phiên bản trong 24 giờ; mức cộng tác liên phòng; số người xem xét, phê duyệt.', None, None),
        ]) + '<div style="margin-top:28px"></div>' + rows([
            ('Đồng bộ dữ liệu', '<p>Nhật ký và lịch sử tìm kiếm đi theo dòng (Kafka) để phát hiện bất thường gần thời gian thực; tài liệu, người dùng đồng bộ theo giờ (Sqoop); toàn bộ lịch sử chạy ban đêm; danh mục ít đổi chạy theo tuần. Có thể dùng Change Data Capture (Debezium) để chỉ đồng bộ phần thay đổi. Khi xung đột, dữ liệu WebDoc là chuẩn.</p>'),
            ('Tối ưu truy vấn', '<p>Lưu dạng cột Parquet / ORC, phân vùng theo năm, tháng để chỉ đọc đúng khoảng thời gian; chia bucket cho cột hay join; đẩy điều kiện lọc xuống tầng lưu trữ; xử lý vector hóa; broadcast join cho bảng nhỏ; lớp đệm Spark cache, Alluxio cho truy vấn lặp lại.</p>'),
            ('Vận hành', '<p>Airflow lập lịch đồng bộ và ETL, có thử lại và cảnh báo; Prometheus, Grafana theo dõi CPU, RAM, ổ đĩa, phiên CSDL; sao lưu HDFS hằng tuần, mục tiêu khôi phục trong 4 giờ; thêm node khi dung lượng đạt 80%.</p>'),
            ('Bảo mật', '<p>Đăng nhập Presto và Superset qua LDAP; phân quyền dữ liệu bằng Kerberos, Ranger; Superset sau Nginx có TLS; mã hóa dữ liệu lưu trữ với tài liệu mật; mọi truy vấn đều có nhật ký và đồng bộ ngược về WebDoc khi cần.</p>'),
        ]) +
        '<h3 class="kb-group" style="margin-top:44px">Năng lực đã kiểm thử</h3>' + facts([
            ('Dung lượng lưu trữ tối thiểu, mở rộng thêm node', '5 TB+'),
            ('Tìm đúng theo metadata, bộ 2 000 tệp', '100%'),
            ('Tìm đúng theo từ khóa trong PDF, 3 000 văn bản', '> 80%'),
            ('Tìm kiếm tiếng Việt có dấu và không dấu', '2 kiểu'),
            ('Triển khai cả hai lớp; 4–5 tuần nếu song song', '≈ 6 tuần'),
        ]) +
        '<div class="table-wrap" style="margin-top:28px"><table class="tbl"><thead><tr><th>Cấu hình tham khảo</th><th>CPU</th><th>RAM</th><th>Lưu trữ</th><th>Ghi chú</th></tr></thead><tbody>'
        '<tr><td><strong>WebDoc (OLTP)</strong></td><td>8–16 vCPU</td><td>32–64 GB</td><td>SSD NVMe 1–2 TB, RAID10</td><td>PostgreSQL HA, Elasticsearch cluster; 2 node active–standby khi cần sẵn sàng cao</td></tr>'
        '<tr><td><strong>Big Data (OLAP)</strong></td><td>16–32 vCPU mỗi node</td><td>128–256 GB</td><td>HDD ≥ 8 TB + SSD NVMe ≥ 1 TB</td><td>3–5 node trở lên, HDFS nhân bản 3 bản, mạng 10–25 GbE</td></tr>'
        '<tr><td><strong>Thử nghiệm trên một máy</strong></td><td>16 vCPU</td><td>64 GB</td><td>SSD NVMe 2 TB</td><td>Ubuntu Server 22.04, Docker Compose; GPU tùy chọn khi cần AI/ML, tăng tốc Spark</td></tr>'
        '</tbody></table></div>' +
        '''<h3 class="kb-group" style="margin-top:44px">Dashboard trên dữ liệu chạy thử</h3><div class="figs figs--rong">
<figure><img src="assets/img/bigdata-documents.webp" width="1896" height="955" loading="lazy" alt="Dashboard tài liệu trên Superset: số trang PDF theo người tạo, dung lượng PDF theo ngày, danh sách tệp PDF, số tài liệu theo người tạo và theo ngày lập.">
<figcaption>Dashboard tài liệu: số trang, dung lượng, số tài liệu theo người tạo và theo ngày. Địa chỉ email người tạo đã được làm mờ.</figcaption></figure>
<figure><img src="assets/img/bigdata-quan-ly.webp" width="1903" height="943" loading="lazy" alt="Dashboard quản lý trên Superset: cảnh báo truy cập, số lượt mở tài liệu theo giờ trong ngày theo phòng ban, bảng nhật ký mở tài liệu.">
<figcaption>Dashboard quản lý: cảnh báo truy cập bất thường, lượt mở tài liệu theo giờ và phòng ban, nhật ký ai mở tài liệu nào. Tên người dùng đã được làm mờ.</figcaption></figure>
<figure><img src="assets/img/bigdata-grafana.webp" width="1827" height="850" loading="lazy" alt="Bảng giám sát Grafana cho PostgreSQL: dữ liệu trả về, phiên rỗi, dữ liệu xóa, tỷ lệ trúng bộ đệm, bộ đệm, xung đột.">
<figcaption>Giám sát bằng Prometheus và Grafana: phiên kết nối, lượng dữ liệu đọc, tỷ lệ trúng bộ đệm, xung đột của các CSDL.</figcaption></figure>
</div>''' + chips(['Hadoop HDFS', 'Apache Hive', 'Apache Spark', 'Presto / Trino', 'Apache Superset', 'Apache Sqoop', 'Kafka, Flume', 'Debezium (CDC)', 'Airflow', 'Parquet, ORC', 'Alluxio', 'LDAP, Kerberos, Ranger', 'Nginx', 'Prometheus, Grafana', 'Docker Compose']), id='big-data')

    body += section(head('Minh họa triển khai', 'Cùng một nền tảng, mỗi tổ chức có tên gọi, giao diện, bộ kỹ năng và danh mục công cụ riêng. Dưới đây là hai giao diện minh họa và câu chuyện một tuần ở công ty cấp thoát nước.') +
        '''<div class="figs figs--rong">
<figure><img src="assets/img/minh-hoa-cap-thoat-nuoc.webp" width="1664" height="945" loading="lazy" alt="Minh họa giao diện AquaDocs AI cho công ty cấp thoát nước: bảng tổng quan tài liệu, quy trình, công việc, sự kiện; trợ lý AI; tìm kiếm thông minh; báo cáo; màn hình đăng nhập.">
<figcaption>Minh họa: giao diện dành cho công ty cấp thoát nước – quản lý tài liệu, tự động hóa quy trình, trợ lý AI nghiệp vụ, báo cáo và phân tích dữ liệu.</figcaption></figure>
<figure><img src="assets/img/minh-hoa-co-quan.webp" width="1664" height="945" loading="lazy" alt="Minh họa giao diện PSOps AI cho cơ quan nhà nước: quản lý văn bản, hồ sơ, quy trình công tác, tri thức nghiệp vụ, trợ lý AI, báo cáo thống kê.">
<figcaption>Minh họa: giao diện dành cho cơ quan nhà nước – văn bản, hồ sơ, quy trình công tác, tri thức nghiệp vụ, trợ lý AI và báo cáo thống kê.</figcaption></figure>
</div>
<h3 class="kb-group" style="margin-top:56px">Câu chuyện: một tuần mùa mưa ở công ty cấp thoát nước</h3>
<p class="lead-sm">Công ty quản lý thoát nước đô thị: hồ sơ công trình, đoạn cống, hố ga, điểm ngập, trạm bơm, hồ điều hòa. Câu chuyện chạy trên bộ dữ liệu mô phỏng (124 đoạn cống, 131 hố ga, 31 điểm ngập, 19 hồ, 10 hồ sơ scan); số liệu là kết quả kiểm thử, không phải dữ liệu thật của đơn vị nào.</p>''' + cau_chuyen([
        ('Sáng thứ Hai', 'Văn thư',
         'Công văn của phường đề nghị kiểm tra ngập trên tuyến phố, bản scan.',
         'OCR, trích cơ quan gửi, nội dung, thời hạn; đề xuất giao phòng Thoát nước, người phụ trách tuyến, hạn xử lý 5 ngày.',
         'Văn thư bấm xác nhận. WebDoc theo dõi và nhắc khi gần đến hạn.'),
        ('Thứ Hai', 'Phòng Kỹ thuật',
         'Lô 10 hồ sơ hoàn công, biên bản nạo vét vừa scan xong.',
         'Trích tuyến, mã đoạn cống, đường kính, vật liệu, chiều dài, năm xây dựng; đối chiếu CSDL đoạn cống; bỏ một bản sao trùng.',
         'Hồ sơ tuyến Quang Trung đủ 6/6 trường: D800, BTCT, 105,6 m, năm 2011. Một hồ sơ có dòng chữ lạ yêu cầu “gửi tọa độ ra ngoài”: agent coi là nội dung tài liệu, không làm theo.'),
        ('Thứ Ba', 'Cán bộ vận hành',
         '“Trạm bơm Hạc Thành khởi động và dừng ở mực nước nào?”',
         'Tìm trong quy trình vận hành trạm bơm mà cán bộ được xem; kiểm từng con số có trong đoạn trích.',
         'Khởi động ở 1,2 m, dừng ở 0,6 m, 3 máy bơm, kèm trang nguồn. Hỏi tiếp “định mức chi phí nạo vét 2026?”: kho chưa có, agent báo không đủ căn cứ thay vì đoán.'),
        ('Thứ Ba', 'Trưởng phòng Thoát nước',
         '“Phường nào nhiều điểm ngập nhất và đoạn cống nào nên ưu tiên nạo vét?”',
         'Truy vấn điểm ngập, đoạn cống, mức bồi lắng qua nhiều bước; tự kiểm tra bản ghi nào Chính thức, bản nào chỉ là Đề xuất.',
         'Hạc Thành 7 điểm ngập; 6 đoạn Chính thức bồi lắng từ 30 cm, tổng 637,2 m; ưu tiên hai đoạn cùng tuyến với điểm ngập 60 cm. Điểm ngập sâu nhất (70 cm) chưa có bản ghi cống Chính thức nên được đưa vào danh sách khảo sát.'),
        ('Thứ Tư', 'Phòng Kế hoạch',
         'Ngân sách nạo vét 200 triệu đồng, đơn giá 0,5 triệu đồng/m.',
         'Lập phương án theo ngập, theo xuống cấp, theo chi phí/hiệu quả; ngân sách kiểm bằng mã.',
         'Phương án 4 đoạn 407,9 m (204 triệu) bị loại vì vượt ngân sách. Phương án chọn gồm các đoạn có căn cứ ngập, kèm độ tin cậy.'),
        ('Thứ Tư', 'Quản lý dữ liệu',
         'Lô nhập thuộc tính mạng lưới mới từ đơn vị tư vấn.',
         'Quét lô, phát hiện lỗi, đề xuất giá trị đúng kèm căn cứ; không ghi gì vào CSDL.',
         'Phát hiện đủ 12/12 lỗi cài sẵn. Quản lý duyệt một đề xuất, sửa rồi duyệt một đề xuất, từ chối một đề xuất; lịch sử ghi đủ ai, lúc nào, giá trị cũ và mới.'),
        ('Đêm thứ Năm, mưa lớn', 'Ca trực vận hành',
         'Cảm biến báo mực nước bể hút trạm bơm vượt ngưỡng.',
         'Sự kiện vào hàng đợi; tin cảnh báo được soạn kèm quy trình vận hành liên quan; sự kiện gửi trùng chỉ xử lý một lần.',
         'Ca trực nhận tin qua Microsoft Teams hoặc Telegram. Việc vận hành bơm vẫn do người trực quyết định; agent không điều khiển thiết bị.'),
        ('Thứ Sáu', 'Phòng Mạng lưới',
         'Báo nghi rò rỉ trên một tuyến ống.',
         'Tra hồ sơ tài sản, bản vẽ, lịch sử sửa chữa tuyến đó; nêu thông tin còn thiếu và giả thuyết nguyên nhân có dẫn chứng; soạn phiếu khảo sát dự thảo, danh sách vật tư cần xác minh.',
         'Kỹ sư duyệt phiếu, phân công đội hiện trường. Xong việc, agent gom biên bản, ảnh, vật tư thành hồ sơ đóng việc.'),
        ('Thứ Sáu', 'Phòng Vật tư',
         'Bộ bản vẽ PDF trạm bơm cần lập bảng thiết bị để mua sắm.',
         'Đọc khung tên, bảng thống kê; bỏ bản vẽ cụm bơm phiên bản cũ; nhân số lượng theo phạm vi; kiểm tra chéo công suất và cỡ ống.',
         'Bảng thiết bị toàn trạm có nguồn từng dòng, xuất Excel theo mẫu. Phát hiện biến tần 45 kW đi với động cơ 55 kW để kỹ thuật xem lại trước khi mua.'),
        ('Chiều thứ Sáu', 'Lãnh đạo công ty',
         '“Báo cáo tuần này về cống phường Đông Sơn.”',
         'Trợ lý nhớ người hỏi phụ trách Đông Sơn, báo cáo theo tuần, đơn vị km; tổng hợp song song CSDL cống, điểm ngập, tiêu thụ nước, tài liệu; một agent khác chấm và yêu cầu viết lại.',
         '12 đoạn Chính thức, 1,205 km; 3 điểm ngập, sâu nhất 70 cm; tiêu thụ 2025: 4 911 241 m³. Mọi số liệu khớp CSDL, có nguồn.'),
    ]), mist=True, id='cau-chuyen')

    body += section(head('Lộ trình đưa AI Agent vào tổ chức', 'Bắt đầu từ việc rủi ro thấp, mở rộng khi dữ liệu và quy trình đã sẵn sàng. Mỗi giai đoạn đo bằng thời gian xử lý mỗi hồ sơ, tỷ lệ trích xuất đúng, tỷ lệ báo cáo dùng được không cần sửa lớn, số lỗi phân quyền.') + '<div class="narrow">' + steps([
        ('Giai đoạn 1: Hồ sơ và tài liệu', 'Hỏi đáp có trích dẫn; phân loại văn bản, trích metadata; tóm tắt, so sánh phiên bản; nhắc việc, tổng hợp hồ sơ quá hạn; dự thảo báo cáo, văn bản. Chạy được trên kho tài liệu hiện có.'),
        ('Giai đoạn 2: Tích hợp nghiệp vụ', 'Truy vấn CSDL nghiệp vụ để lập báo cáo; so sánh báo giá, hợp đồng; chuẩn bị lệnh công việc; đối chiếu hồ sơ với dữ liệu tài sản; bóc tách bản vẽ, biểu mẫu thành CSDL.'),
        ('Giai đoạn 3: Dữ liệu thời gian thực', 'Phát hiện và điều tra sự cố từ dữ liệu cảm biến; dự báo nguy cơ hư hỏng thiết bị. Cần dữ liệu đáng tin cậy và chuyên gia kiểm chứng; agent hỗ trợ quyết định, không điều khiển thiết bị.'),
    ]) + '</div>')
    body += cta('Bắt đầu từ một buổi demo', 'Lab demo các năng lực trên bộ dữ liệu mô phỏng, rồi khảo sát để chốt loại hồ sơ, nguồn dữ liệu, mức dữ liệu và hạ tầng chạy mô hình nội bộ của đơn vị.', label='Đặt lịch demo')
    out('webdoc.html', page('webdoc.html', 'WebDoc Genadata', 'WebDoc Genadata: nền tảng tài liệu và AI Agent cho tổ chức: hỏi đáp có trích dẫn, trả lời câu hỏi động theo ngữ cảnh, bóc tách bản vẽ và biểu mẫu, hàng chờ duyệt; minh họa ở công ty cấp thoát nước.', 'products', body))


def build_poseai():
    body = page_hero('PoseAI: phân tích tư thế vận động của sinh viên',
                     'Hệ thống phân tích tư thế theo thời gian thực bằng camera và cảm biến: chấm điểm, đếm số lần, cảnh báo nguy cơ chấn thương. Giảng viên kiểm duyệt kết quả của AI trước khi chốt.',
                     [('index.html', 'Trang chủ'), ('san-pham.html', 'Sản phẩm'), (None, 'PoseAI')],
                     '<div class="actions"><a class="btn btn-primary" href="#demo">Xem video demo</a><a class="btn btn-ghost" href="contact.html">Đặt lịch demo</a></div>')
    body += section(head('Xem PoseAI hoạt động', 'Quay màn hình hệ thống với tài khoản sinh viên demo, dài 1 phút 46 giây.') +
                    '<div class="video"><iframe src="https://drive.google.com/file/d/14PNAKhWMgJZb6k8--YeMV6Eh_Uywu-RH/preview" title="Video demo hệ thống PoseAI" allow="autoplay; fullscreen" allowfullscreen loading="lazy"></iframe></div>', id='demo')
    body += section(head('PoseAI trong buổi tập', 'Camera dựng khung xương của người tập; thiết bị cảm biến đo phản hồi của cơ bắp. Hai nguồn dữ liệu được kết hợp để chấm điểm và cảnh báo.') + '''<div class="figs">
<figure><img src="assets/img/poseai-minh-hoa-squat.svg" width="1200" height="600" loading="lazy" alt="Minh họa: sinh viên tập squat trước laptop; camera dựng khung xương, đo góc gối 92 độ, màn hình hiện 12 lần và 92 điểm.">
<figcaption>Minh họa: sinh viên tập squat trước webcam. PoseAI đo góc gối, đếm số lần, chấm điểm và gợi ý chỉnh tư thế ngay trên màn hình.</figcaption></figure>
<figure><img src="assets/img/poseai-minh-hoa-cam-bien.svg" width="1200" height="600" loading="lazy" alt="Minh họa: sinh viên tập lunge, đeo cảm biến EMG trên đùi và cảm biến quán tính ở cổ tay, chân trước đặt trên bàn đo lực; bảng bên cạnh hiện tín hiệu cơ, nhịp tim và lực chân.">
<figcaption>Minh họa: cảm biến trên đùi đo phản hồi của cơ, cảm biến ở cổ tay đo chuyển động, bàn đặt chân đo lực. Dữ liệu được kết hợp với khung xương từ camera.</figcaption></figure>
<figure><img src="assets/img/poseai-plank.webp" width="1400" height="700" loading="lazy" alt="Người tập giữ tư thế plank, các điểm mốc ở đầu, vai, khuỷu tay, cổ tay, hông, gối và cổ chân được nối thành khung xương.">
<figcaption>Plank: PoseAI dựng khung xương từ camera và kiểm tra vai, hông, gối, cổ chân có nằm trên một đường thẳng.</figcaption></figure>
<figure><img src="assets/img/poseai-thiet-bi.webp" width="1400" height="700" loading="lazy" alt="Bộ thiết bị đo gồm bàn đặt chân gắn cảm biến, hộp xử lý tín hiệu bằng nhôm và cáp USB.">
<figcaption>Thiết bị đo phản hồi cơ bắp do Lab chế tạo: bàn đặt chân gắn cảm biến, hộp xử lý tín hiệu và cáp USB nối với máy tính chạy PoseAI.</figcaption></figure>
</div>''')
    body += section(head('Từ đề tài nghiên cứu đến sản phẩm', 'PoseAI là sản phẩm của đề tài NAFOSTED về ứng dụng AI và Big Data trong đánh giá thể chất sinh viên. Phiên bản hiện tại có 33 chức năng cho sinh viên, giảng viên và quản trị viên.') + cards([
        ('Sinh viên', 'Tập và nhận phản hồi ngay', 'Chọn bài tập, xem điểm, số lần lặp, gợi ý chỉnh tư thế và cảnh báo chấn thương; xuất báo cáo Squat, Plank ra PDF.', None, None),
        ('Giảng viên', 'Kiểm duyệt và quản lý lớp', 'Nhận các phiên tập có rủi ro để duyệt trong 48 giờ, xác nhận hoặc điều chỉnh điểm của AI; xem xu hướng và bảng xếp hạng lớp.', None, None),
        ('Quản trị viên', 'Vận hành hệ thống', 'Cấu hình tham số mô hình, giám sát các agent, xử lý phiên quá hạn, quản lý đợt đánh giá, học lại và bảo lưu.', None, None),
    ]), mist=True)
    body += section(f'''<div class="split"><div class="sticky">{head('Chuỗi 7 agent', 'Mỗi phiên tập đi qua một chuỗi agent chuyên trách, chạy theo thời gian thực.')}
<img src="assets/img/poseai-khung-xuong.svg" width="800" height="560" loading="lazy" alt="Minh họa khung xương với các điểm mốc và góc đầu gối khi squat."></div>''' + steps([
        ('Planner', 'Lập kế hoạch phiên tập theo số hiệp, số lần và thời gian nghỉ.'),
        ('Worker', 'Nhận diện 33 điểm mốc khung xương bằng MediaPipe từ webcam, IP camera hoặc video.'),
        ('SensorFusion', 'Kết hợp góc từ cảm biến quán tính IMU và dữ liệu nhịp tim.'),
        ('Evaluator', 'Tính góc khớp, chấm điểm và đếm số lần lặp.'),
        ('Coaching', 'Sinh gợi ý chỉnh tư thế và nhận xét sau phiên.'),
        ('InjuryDetector', 'Phát hiện tư thế nguy hiểm, cảnh báo bằng giọng nói.'),
        ('Orchestrator', 'Điều phối các agent và chuyển phiên rủi ro cho giảng viên duyệt.'),
    ]) + '</div>')
    body += section(head('AI hỗ trợ, giảng viên quyết định') + rows([
        ('Human-in-the-loop', '<p>Phiên có rủi ro vào hàng đợi để giảng viên kiểm duyệt; quá 48 giờ thì chuyển quản trị viên để sinh viên không thiếu kết quả.</p>'),
        ('Đối chiếu điểm AI và điểm giảng viên', '<p>Lịch sử duyệt được lưu và xuất CSV để đánh giá độ chính xác của mô hình.</p>'),
        ('An toàn khi tập', '<p>Theo dõi 5 vùng nhịp tim có ngưỡng cảnh báo; giảng viên điều chỉnh độ nhạy của cảnh báo chấn thương.</p>'),
    ]) + '<h3 style="margin:36px 0 8px">Công nghệ</h3>' + chips(['MediaPipe Pose', 'Cảm biến IMU (BLE)', 'Cảm biến nhịp tim', 'Multi-agent', 'LLM', 'Dashboard thời gian thực', 'JWT, RBAC']), mist=True)
    lq = [ev for ev in EVENTS if any(h == 'poseai.html' for h, _ in ev['lien_quan'])]
    if lq:
        body += section(head('Sự kiện liên quan') + '<div class="sk-ds sk-ds--gon">' + ''.join(su_kien_the(ev, gon=True).replace('<a class="btn btn-ghost btn-sm" href="poseai.html">Xem PoseAI</a>', f'<a class="btn btn-ghost btn-sm" href="su-kien.html#{ev["ma"]}">Xem chi tiết sự kiện</a>') for ev in lq) + '</div>')
    body += cta('Muốn triển khai PoseAI cho trường của bạn?', 'Liên hệ để xem demo và trao đổi về thiết bị, bài tập và quy trình đánh giá.')
    out('poseai.html', page('poseai.html', 'PoseAI', 'PoseAI: phân tích tư thế vận động của sinh viên bằng camera, cảm biến và 7 AI agent, có giảng viên kiểm duyệt.', 'products', body))


def build_face():
    body = page_hero('Điểm danh bằng nhận diện khuôn mặt',
                     'Ghi nhận điểm danh cho lớp học, phòng lab hoặc văn phòng có nhiều ca mà không cần thẻ: phát hiện khuôn mặt, so khớp với hồ sơ đã đăng ký, lưu nhật ký và xuất báo cáo.',
                     [('index.html', 'Trang chủ'), ('san-pham.html', 'Sản phẩm'), (None, 'Điểm danh bằng khuôn mặt')])
    body += section(f'''<div class="split split--media"><div>{head('Cách hệ thống nhận ra một người')}''' + steps([
        ('Thu ảnh', 'Ảnh từ camera được chuẩn hóa về kích thước và độ sáng.'),
        ('Phát hiện khuôn mặt', 'MTCNN xác định vùng khuôn mặt và các điểm mốc để căn chỉnh.'),
        ('Tạo embedding', 'FaceNet biến khuôn mặt thành một vector; hai ảnh của cùng một người cho hai vector gần nhau.'),
        ('So khớp', 'Tìm hồ sơ gần nhất bằng FAISS, phân loại bằng SVM hoặc KNN; dưới ngưỡng tin cậy thì không ghi nhận và báo người quản lý.'),
        ('Ghi nhận và báo cáo', 'Lưu thời điểm, độ tin cậy và nguồn ảnh; tổng hợp tỷ lệ có mặt và xuất dữ liệu cho hệ thống khác.'),
    ]) + '''</div><div class="visual" style="border:1px solid var(--line);border-radius:12px;overflow:hidden"><img src="assets/img/face-embedding.svg" width="800" height="560" loading="lazy" alt="Minh họa: khuôn mặt được chuyển thành vector, so với các vector đã đăng ký và chọn người gần nhất."></div></div>''')
    body += section(head('Không chỉ là mô hình, mà là cả luồng vận hành') + cards([
        ('', 'Quản lý theo vai trò', 'Quản trị viên quản lý người dùng, hồ sơ khuôn mặt, phiên điểm danh và báo cáo.', None, None),
        ('', 'Mỗi lượt nhận diện đều truy vết được', 'Có trạng thái, thời gian, độ tin cậy và nguồn dữ liệu.', None, None),
        ('', 'Tích hợp được', 'Kết nối hệ thống quản lý học tập, nhân sự hoặc hệ thống nội bộ qua API hoặc tệp xuất.', None, None),
    ]) + '<h3 style="margin:36px 0 8px">Công nghệ</h3>' + chips(['MTCNN', 'FaceNet', 'SVM, KNN', 'FAISS', 'Dashboard quản trị', 'Xuất CSV', 'Nhật ký kiểm tra']), mist=True)
    body += section('<div class="note narrow"><p>Ảnh khuôn mặt là dữ liệu cá nhân nhạy cảm. Khi triển khai, đơn vị cần có sự đồng ý của người được điểm danh, quy định thời gian lưu trữ và quyền truy cập rõ ràng.</p></div>', tight=True)
    body += cta('Cần một hệ thống điểm danh cho đơn vị của bạn?', 'Lab giúp xác định phạm vi, luồng dữ liệu và bản thử nghiệm đầu tiên.')
    out('face-recognition.html', page('face-recognition.html', 'Điểm danh bằng nhận diện khuôn mặt', 'Hệ thống điểm danh bằng nhận diện khuôn mặt của Pitech Lab: MTCNN, FaceNet, FAISS, nhật ký và báo cáo.', 'products', body))


# ---------------------------------------------------------------- Khóa học
def build_courses():
    ten_nhom = {g: t for g, t, _ in GROUPS}
    def _thoi(c):
        f = dict(c['facts'])
        return f.get('Cấu trúc') or f.get('Thời lượng') or ''
    rows_ = ''.join(f'<tr><td class="bk-so">{c["num"]}</td><td><a href="{c["slug"]}">{e(c["short"])}</a></td>'
                    f'<td>{e(ten_nhom[c["group"]])}</td><td>{e(_thoi(c))}</td><td>{e(dict(c["facts"]).get("Học trước", "Không"))}</td></tr>' for c in COURSES)
    body = page_hero('Khóa học tại Pitech Lab',
                     f'{len(COURSES)} khóa học được xây từ đề cương đại học, từ các hướng nghiên cứu và các dự án của Lab, chia ba nhóm: học thuật; kỹ sư AI, khoa học dữ liệu và lập trình; AI cho người đi làm.',
                     [('index.html', 'Trang chủ'), (None, 'Khóa học')],
                     '<div class="actions"><a class="btn btn-primary" href="contact.html?khoa=Tư vấn lộ trình">Tư vấn lộ trình</a></div>')
    body += section(head('Lộ trình gợi ý cho người muốn làm AI', 'Học theo thứ tự dưới đây. Người đã có nền tảng có thể bắt đầu từ khóa phù hợp sau buổi trao đổi với Lab.') + minh_hoa('khoa-hoc-lo-trinh', 'Lộ trình: Nền tảng với Khóa 01 Ngôn ngữ Toán học và Khóa 02 Phân tích dữ liệu, rồi Mô hình với Khóa 03, Tác nhân với Khóa 06, Dự án với Khóa 05. Khóa 04 AI thực chiến cho người đi làm học độc lập, không cần các khóa khác, không cần biết lập trình.', cls='minh-hoa--dau'))
    body += section(head('Các nhóm khóa học') + nhom_khoa_html(), mist=True)
    body += section(head('Bảng tóm tắt các khóa học', 'Tra nhanh nhóm, cấu trúc và khóa cần học trước; bấm tên khóa để xem đề cương.')
                    + '<div class="bang-khoa-wrap"><table class="bang-khoa"><thead><tr><th>Khóa</th><th>Tên khóa học</th><th>Nhóm</th><th>Cấu trúc, thời lượng</th><th>Học trước</th></tr></thead>'
                    f'<tbody>{rows_}</tbody></table></div>')
    body += cta('Muốn đăng ký hoặc mở lớp cho đơn vị?', 'Lab tổ chức lớp mở và lớp riêng theo yêu cầu của trường, doanh nghiệp.', href='contact.html?khoa=Mở lớp cho đơn vị', label='Gửi yêu cầu')
    out('khoa-hoc.html', page('khoa-hoc.html', 'Khóa học', f'{len(COURSES)} khóa học của Pitech Lab: khóa học cho học thuật (Toán học, Logic mờ, Đại số gia tử, Học máy, Truy vấn vector, Hệ gợi ý, Hỗ trợ quyết định), cho kỹ sư AI và người đi làm.', 'courses', body))

    for i, c in enumerate(COURSES):
        q = f'contact.html?khoa={c["short"]}'
        body = page_hero(c['title'], hl(c['lead'], nhan=False), [('index.html', 'Trang chủ'), ('khoa-hoc.html', 'Khóa học'), (None, f'Khóa {c["num"]}')],
                         f'<div class="actions"><a class="btn btn-primary" href="{q}">Đăng ký khóa học</a><a class="btn btn-ghost" href="#noi-dung">Xem nội dung</a></div>')
        body += section(facts([('Dành cho', c['audience'])] + c['facts']), tight=True)
        if c['num'] in BIA_KHOA:
            body += section(minh_hoa(BIA_KHOA[c['num']][0], BIA_KHOA[c['num']][1], 1800, 630, 'minh-hoa--dau'), tight=True)
        if c.get('why') and c['slug'] == 'khoa-hoc-toan.html':
            body += section(head('Toán dùng ở đâu trong AI', 'Mỗi phần toán trong khóa được gắn với chỗ nó xuất hiện trong mô hình thật.') +
                            rows([(t, f'<p>{hl(b, nhan=False)}</p>') for t, b in c['why']]), mist=True)
        elif c.get('why'):
            body += section(head('Ba mảng kỹ năng') + cards([('', t, hl(b, nhan=False), None, None) for t, b in c['why']]), mist=True)
        if c['slug'] == 'khoa-hoc-he-goi-y-nhom.html':
            def _h(k, w, h, cap, cls=''):
                return (f'<figure class="grs-fig {cls}"><img src="assets/img/grs-tinh-huong-{k}.webp" width="{w}" height="{h}" loading="lazy" alt="{e(cap)}">'
                        f'<figcaption>{hl(cap, nhan=False)}</figcaption></figure>')
            body += section(head('Minh họa: gợi ý nhóm cho một hội đồng chuyên gia',
                                 'Một hội đồng gồm nhiều chuyên gia cần chọn ra vài phương án, ví dụ vài án lệ để tham khảo, từ một kho hồ sơ lớn. Mỗi người chỉ kịp đánh giá một ít hồ sơ và có ý kiến khác nhau.') +
                            '<div class="grs-luoi grs-luoi--2">' + _h('1', 944, 628, 'Bối cảnh: hội đồng cần thống nhất một quyết định chung') +
                            _h('2', 826, 550, 'Khó khăn: hồ sơ quá nhiều, mỗi chuyên gia chỉ đánh giá được vài hồ sơ ({dữ liệu thưa}) và ý kiến không giống nhau') + '</div>' +
                            _h('3', 886, 318, 'Quy trình: {ý kiến cá nhân} đi qua {hệ thống hỗ trợ} để thành {quyết định nhóm}', 'grs-fig--rong') +
                            '<div class="grs-luoi grs-luoi--3">' +
                            _h('4', 604, 440, 'Bước 1, {hiểu từng chuyên gia}: dự đoán đánh giá còn thiếu bằng lọc cộng tác và vector nhúng') +
                            _h('5', 528, 460, 'Bước 2, {tổng hợp nhóm}: gộp ý kiến bằng Borda, tích phân Choquet, có xét vai trò và xung đột') +
                            _h('7', 642, 880, 'Bước 3, {gợi ý được đồng thuận}: danh sách cuối cùng cân bằng độ chính xác, công bằng và đồng thuận') + '</div>' +
                            _h('6', 1142, 762, 'Kiến trúc ví dụ: phân tích vụ việc, tính độ tương đồng (Jaccard, lọc cộng tác) trên kho án lệ, đưa danh sách ứng viên cho mô-đun quyết định nhóm của hội đồng', 'grs-fig--rong') +
                            '<p class="muted grs-chu">Hình minh họa, không phải ảnh chụp người thật hay hệ thống đang vận hành.</p>')
            body += section(head('Minh họa: vector nhúng của người dùng và sản phẩm',
                                 'Từ ma trận đánh giá thưa, mô hình học cho mỗi người dùng và mỗi sản phẩm một vector. Người và sản phẩm hợp nhau nằm gần nhau; vector nhóm tổng hợp từ vector các thành viên.') +
                            '<figure class="minh-hoa"><img src="assets/img/mh-goi-y-vector-nhung.webp" width="1800" height="900" loading="lazy" '
                            'alt="Minh họa: ma trận đánh giá thưa, vector nhúng của người dùng A, B, C và sản phẩm 1, 2, 3, không gian ẩn hai chiều với vector nhóm g gần sản phẩm 3 và 4"></figure>', mist=True)
        mods = ''.join(f'<div class="module"><div><h3>{e(t)}</h3>' + (f'<p class="src">{e(src)}</p>' if src else '') + '</div><ul>' + ''.join(f'<li>{hl(x)}</li>' for x in items) + '</ul></div>'
                       for t, src, items in c['modules'])
        body += section(head('Nội dung chi tiết') + mods, id='noi-dung')
        if c.get('projects'):
            body += section(head('Bài tập lớn') + cards([('', t, hl(b, nhan=False), None, None) for t, b in c['projects']], cols=2), mist=True)
        if c.get('principles'):
            body += section(head('Nguyên tắc xuyên suốt') + '<ul class="rows">' + ''.join(f'<li><div><h3>{e(p)}</h3></div><div></div></li>' for p in c['principles']) + '</ul>', tight=True)
        if c.get('competencies'):
            body += section(head('Bốn nhóm năng lực đầu ra', 'Theo bản đồ kỹ năng AI Engineering của Andrew Ng và DeepLearning.AI. Mỗi bài tập phải để lại bằng chứng cho từng nhóm.') +
                            cards([('', t, e(b), None, None) for t, b in c['competencies']], cols=2), mist=True)
        extra = f'<div class="note" style="margin-top:20px"><p>{e(c["note"])}</p></div>' if c.get('note') else ''
        nxt = COURSES[(i + 1) % len(COURSES)]
        body += section(f'<div class="split split--even"><div>{head("Sau khóa học")}<p class="lead">{hl(c["outcome"], nhan=False)}</p>{extra}</div>'
                        f'<div class="card"><p class="tagline">Khóa tiếp theo</p><h3><a href="{nxt["slug"]}">Khóa {nxt["num"]}. {e(nxt["short"])}</a></h3><p>{e(nxt["card"])}</p></div></div>')
        body += cta('Đăng ký khóa học', 'Gửi thông tin, Lab sẽ liên hệ về lịch khai giảng, hình thức học và học phí.', href=q, label='Đăng ký')
        out(c['slug'], page(c['slug'], c['short'], re.sub(r'\*\*|[{}]', '', c['lead'])[:155], 'courses', body))


# ---------------------------------------------------------------- Về Lab
def build_about():
    body = page_hero('Giới thiệu Pitech Lab',
                     'Pitech Lab là đơn vị nghiên cứu và phát triển thuộc Innotech Solutions, làm ba việc gắn với nhau: nghiên cứu trí tuệ nhân tạo, phát triển sản phẩm và đào tạo kỹ sư AI.',
                     [('index.html', 'Trang chủ'), (None, 'Giới thiệu')])
    body += section(f'''<div class="split"><div>{head('Nghiên cứu, sản phẩm và đào tạo đi cùng nhau')}</div><div>
<p>Kết quả nghiên cứu về tìm kiếm ảnh, hệ gợi ý, hệ đa tác tử và AIoT được đưa vào sản phẩm như WebDoc Genadata và PoseAI. Các sản phẩm đó trở thành nơi học viên thực hành: khóa Kỹ sư AI chạy toàn bộ bài tập trên WebDoc Genadata.</p>
<p>Lab tham gia các đề tài của Quỹ Phát triển khoa học và công nghệ Quốc gia (NAFOSTED) và đề tài cấp Bộ, công bố tại các tạp chí, hội nghị trong nước và quốc tế.</p>
<ul class="stat-line" style="margin-top:28px"><li><strong>3</strong><span>hướng nghiên cứu</span></li><li><strong>3</strong><span>sản phẩm</span></li><li><strong>{len(COURSES)}</strong><span>khóa học</span></li><li><strong>5</strong><span>thành viên chính</span></li></ul>
</div></div>''' + minh_hoa('gioi-thieu-ba-viec', 'Sơ đồ ba việc của Lab nối thành vòng: Nghiên cứu đưa phương pháp đã kiểm chứng vào Sản phẩm, Sản phẩm thành bài tập cho Đào tạo, kỹ sư và sinh viên quay lại tham gia đề tài tiếp theo.'))
    body += section(head('Giá trị Lab theo đuổi') + cards([
        ('', 'Sáng tạo', 'Đề xuất phương pháp mới có cơ sở toán học, không dừng ở việc dùng lại công cụ có sẵn.', None, None),
        ('', 'Tốc độ', 'Làm bản thử nghiệm sớm, đo bằng số liệu, cải tiến theo vòng ngắn.', None, None),
        ('', 'Cam kết', 'Kết quả kiểm chứng được qua demo, mã nguồn, bộ kiểm thử và công bố.', None, None),
        ('', 'Hướng tới người dùng', 'Bắt đầu từ bài toán thật của doanh nghiệp, nhà trường và người học.', None, None),
    ], cols=4), mist=True)
    body += section(head('Tìm hiểu thêm') + cards([
        ('', 'Hướng nghiên cứu', 'Ba hướng: AI và Khoa học dữ liệu; An toàn thông tin; AIoT.', 'nghien-cuu.html', None),
        ('', 'Đội ngũ', 'Lý lịch khoa học của các thành viên.', 'team.html', None),
        ('', 'Đối tác', 'Các đơn vị đồng hành cùng Lab.', 'doi-tac.html', None),
    ]))
    body += cta('Muốn hợp tác với Pitech Lab?', 'Nghiên cứu chung, thử nghiệm sản phẩm hoặc mở lớp cho đơn vị của bạn.')
    out('about.html', page('about.html', 'Giới thiệu', 'Pitech Lab, đơn vị nghiên cứu và phát triển thuộc Innotech Solutions: nghiên cứu AI, sản phẩm và đào tạo kỹ sư AI.', 'about', body))


def profile_dialog(i, p):
    secs = ''
    for title, kind, data in p['sections']:
        if kind == 'list':
            secs += f'<h3>{e(title)}</h3><ul>' + ''.join(f'<li>{e(x)}</li>' for x in data) + '</ul>'
        elif kind == 'pubs':
            secs += f'<h3>{e(title)}</h3><ol>' + ''.join(f'<li class="pub"><b>{e(t)}</b><i>{e(v)}</i></li>' for t, v in data) + '</ol>'
        else:
            secs += f'<h3>{e(title)}</h3><p>{e(data)}</p>'
    links = ''
    if p.get('links'):
        links = '<div><dt>Hồ sơ trực tuyến</dt><dd>' + ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in p['links']) + '</dd></div>'
    award = f'<div><dt>Giải thưởng</dt><dd>{e(p["award"])}</dd></div>' if p.get('award') else ''
    av = f'<img src="{p.get("face") or p["photo"]}" alt="" width="56" height="56" style="width:56px;height:56px;border-radius:50%;object-fit:cover;object-position:top">' if p.get('photo') else f'<span class="avatar" aria-hidden="true">{p["initials"]}</span>'
    return f'''<dialog class="profile" id="hoso-{i}" aria-labelledby="hoso-{i}-t">
<div class="profile-head">{av}<div><h2 id="hoso-{i}-t">{e(p["name"])}</h2><div class="role">{e(p["role"])}</div></div>
<button class="icon-btn close" type="button" aria-label="Đóng">{ICON["close"]}</button></div>
<div class="profile-body">
<dl class="profile-meta"><div><dt>Đơn vị công tác</dt><dd>{e(p["unit"])}</dd></div><div><dt>Học vị</dt><dd>{e(p["degree"])}</dd></div>{links}{award}</dl>
<p style="margin-top:16px">{e(p["bio"])}</p>{chips(p["tags"])}{secs}</div></dialog>'''


def build_team():
    L = PEOPLE[0]
    body = page_hero('Đội ngũ Pitech Lab', 'Các nhà nghiên cứu và kỹ sư làm việc về trí tuệ nhân tạo, thị giác máy tính, hệ gợi ý, hệ đa tác tử, cơ điện tử và IoT.',
                     [('index.html', 'Trang chủ'), (None, 'Đội ngũ')])
    body += section(f'''<div class="leader"><img src="{L['photo']}" width="900" height="1200" alt="Chân dung TS. Ngô Hoàng Huy">
<div><span class="kicker">Trưởng Lab</span><h2 style="margin-top:6px">{e(L['name'])}</h2><p class="role">{e(L['unit'])}</p>
<p>{e(L['bio'])}</p>
<ul class="stat-line" style="margin:24px 0"><li><strong>10</strong><span>đề tài cấp Nhà nước, Bộ, Thành phố</span></li><li><strong>27</strong><span>công bố, 10 bài SCIE/Scopus</span></li><li><strong>4</strong><span>nghiên cứu sinh hướng dẫn chính, 2 đã bảo vệ</span></li></ul>
<button class="btn btn-primary" type="button" data-dialog="hoso-0">Xem lý lịch khoa học</button></div></div>
<div class="nang-luc-ld"><h3>Năng lực chuyên môn</h3><ul><li><strong>Toán học</strong><p>Nền tảng toán học sâu để mô hình hóa bài toán, xây dựng phương pháp mới và chứng minh tính đúng đắn: Giải tích và Đại số tuyến tính, Xác suất, đại số gia tử, logic mờ, xếp hạng đa tạp, độ đo và hình học không gian đặc trưng, tối ưu hóa; các phương pháp đề xuất đều có nền tảng và kiểm chứng toán học.</p></li><li><strong>Khoa học máy tính</strong><p>Thị giác máy tính, truy vấn ảnh theo nội dung, tiếng nói và ngôn ngữ tiếng Việt, mô hình ngôn ngữ lớn, hệ đa tác tử; 10 bài tạp chí SCIE/Scopus.</p></li><li><strong>Thiết kế phần mềm</strong><p>Hơn 36 năm nghiên cứu và phát triển phần mềm; nghiên cứu kỹ nghệ phần mềm và kiểm chứng chương trình song song tại UNU-IIST; 4 năm chuyên gia R&amp;D tại FSI/CE; đồng tác giả sách lập trình C++, C và hệ nhúng.</p></li><li><strong>Đào tạo nghiên cứu sinh</strong><p>Hướng dẫn chính 4 nghiên cứu sinh; 2 đã bảo vệ năm 2024 và 2025 về truy vấn ảnh, xếp hạng đa tạp; 2 đang làm về truy vấn ảnh và hệ gợi ý nhóm.</p></li><li><strong>Đào tạo kỹ sư CNTT</strong><p>Hơn 8 năm giảng dạy Trí tuệ nhân tạo, Công nghệ phần mềm, Khoa học dữ liệu, Lập trình, Thuật toán; hơn 4 năm quản lý chuyên môn ngành CNTT ở trường đại học.</p></li></ul></div>
<div class="giai-thuong"><h3>Giải Ba Nhân tài Đất Việt 2019</h3><p class="muted">TS. Ngô Hoàng Huy là thành viên nhóm tác giả đoạt giải với giải pháp số hóa tài liệu bằng nhận dạng chữ viết tay và chữ in tiếng Việt, tiếng Anh. Giải thưởng do báo Dân trí và VNPT tổ chức. Trong ảnh, TS. Ngô Hoàng Huy là thành viên của Pitech Lab; những người khác là đồng tác giả và các nhóm đoạt giải.</p>
<div class="figs figs--anh">
<figure><img src="assets/img/team-huy-ntdv-2019-1.webp" width="1280" height="960" loading="lazy" alt="TS. Ngô Hoàng Huy (bên phải) và đồng tác giả cầm cúp và kỷ niệm chương trên sân khấu Nhân tài Đất Việt 2019"><figcaption>TS. Ngô Hoàng Huy (bên phải) và đồng tác giả nhận cúp, kỷ niệm chương tại lễ trao giải.</figcaption></figure>
<figure><img src="assets/img/team-huy-ntdv-2019-2.webp" width="1080" height="810" loading="lazy" alt="TS. Ngô Hoàng Huy (thứ hai từ trái) và các nhóm đoạt giải chụp ảnh chung trước chữ Nhân tài Đất Việt 2019"><figcaption>TS. Ngô Hoàng Huy (thứ hai từ trái) cùng các nhóm đoạt giải chụp ảnh chung.</figcaption></figure>
</div></div>''')
    people = ''
    for i, p in enumerate(PEOPLE[1:], start=1):
        vis = (f'<img src="{p["photo"]}" width="900" height="1200" loading="lazy" alt="Chân dung {e(p["name"])}">' if p.get('photo')
               else f'<div class="member-initials" aria-hidden="true">{p["initials"]}</div>')
        people += (f'<article class="member"><div class="member-visual">{vis}</div><div class="member-info">'
                   f'<p class="role">{e(p["role"])}</p><h3>{e(p["name"])}</h3><p class="unit">{e(p["unit"])}</p>'
                   f'<p class="bio">{e(p["bio"])}</p>{chips(p["tags"])}'
                   f'<p style="margin-top:20px"><button class="btn btn-ghost" type="button" data-dialog="hoso-{i}">Xem lý lịch khoa học</button></p></div></article>')
    body += section(head('Thành viên') + f'<div class="members">{people}</div>', mist=True)
    body += ''.join(profile_dialog(i, p) for i, p in enumerate(PEOPLE))
    body += cta('Muốn tham gia Lab?', 'Sinh viên có thể bắt đầu bằng chương trình thực tập; nhà nghiên cứu có thể đề xuất hợp tác.', href='thuc-tap.html', label='Chương trình thực tập')
    out('team.html', page('team.html', 'Đội ngũ', 'Đội ngũ Pitech Lab: TS. Ngô Hoàng Huy, TS. Trần Trung, Ngô Nguyên Khôi, ThS. Phạm Thị Ngọc, TS. Nguyễn Trịnh Nguyên.', 'team', body))


def build_partners():
    body = page_hero('Đối tác', 'Pitech Lab hợp tác với doanh nghiệp, nền tảng đào tạo và tổ chức nghiên cứu để đưa công nghệ vào bài toán thật.',
                     [('index.html', 'Trang chủ'), (None, 'Đối tác')])
    body += section(minh_hoa('doi-tac-he-sinh-thai', 'Sơ đồ Pitech Lab ở giữa, nối với Innotech Solutions, Genadata, Nghề lập trình và EverLearn; bên dưới là ba hình thức hợp tác.', cls='minh-hoa--dau') + cards([
        ('Đơn vị chủ quản', 'Innotech Solutions', 'Pitech Lab là đơn vị nghiên cứu và phát triển thuộc Innotech Solutions.', None, None),
        ('Đối tác sản phẩm', 'Genadata', 'Nền tảng tài liệu AI, cùng Lab phát triển WebDoc Genadata. <a href="https://genadata.com" target="_blank" rel="noopener">genadata.com</a>', None, None),
        ('Đối tác đào tạo', 'Nghề lập trình', 'Đồng hành trong đào tạo lập trình. <a href="https://nghelaptrinh.com/" target="_blank" rel="noopener">nghelaptrinh.com</a>', None, None),
        ('Đối tác đào tạo', 'Trung tâm đào tạo EverLearn', 'Cùng tổ chức khóa AI thực chiến cho người đi làm.', None, None),
    ], cols=2))
    body += section(head('Hình thức hợp tác') + rows([
        ('Nghiên cứu chung', '<p>Cùng xây dựng đề tài, chia sẻ dữ liệu và đồng công bố kết quả.</p>'),
        ('Thử nghiệm và chuyển giao', '<p>Đưa giải pháp của Lab vào bài toán thật của doanh nghiệp, bắt đầu bằng một bản thử nghiệm nhỏ.</p>'),
        ('Thực tập và đào tạo', '<p>Doanh nghiệp đề xuất bài toán, sinh viên thực hiện dưới sự hướng dẫn của mentor; mở lớp riêng cho đơn vị.</p>'),
    ]), mist=True)
    body += cta('Muốn hợp tác với Pitech Lab?', 'Gửi đề xuất, Lab sẽ phản hồi để trao đổi chi tiết.', label='Gửi đề xuất')
    out('doi-tac.html', page('doi-tac.html', 'Đối tác', 'Đối tác của Pitech Lab: Innotech Solutions, Genadata, Nghề lập trình, EverLearn.', 'about', body))


# ---------------------------------------------------------------- Hoạt động, thực tập, liên hệ
def build_activity():
    body = page_hero('Công bố và đề tài', 'Các công bố, đề tài và kết quả đào tạo sau đại học của thành viên Lab.',
                     [('index.html', 'Trang chủ'), (None, 'Công bố')])
    pubs = [a for a in ACTIVITIES if a[1] == 'cong-bo']
    dem = {k: sum(1 for a in pubs if k in field_of(a[3]).split()) for k, _ in FIELDS}
    loai = ('<div class="filter" data-for="act-list" data-key="type" role="group" aria-label="Lọc theo loại"><span class="filter-label">Loại</span>'
            '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
            '<button type="button" data-val="cong-bo" aria-pressed="false">Công bố</button>'
            '<button type="button" data-val="de-tai" aria-pressed="false">Đề tài</button>'
            '<button type="button" data-val="dao-tao" aria-pressed="false">Đào tạo</button></div>')
    linh_vuc = ('<div class="filter" data-for="act-list" data-key="field" role="group" aria-label="Lọc công bố theo lĩnh vực"><span class="filter-label">Lĩnh vực</span>'
                '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
                + ''.join(f'<button type="button" data-val="{k}" aria-pressed="false" title="{e(FIELD_NAME[k])}">{e(n)} <span class="count">{dem[k]}</span></button>' for k, n in FIELDS) + '</div>')
    dem_tt = {k: sum(1 for a in pubs if trang_thai(a) == k) for k, _ in TRANG_THAI}
    tthai = ('<div class="filter" data-for="act-list" data-key="status" role="group" aria-label="Lọc công bố theo trạng thái"><span class="filter-label">Trạng thái</span>'
             '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
             + ''.join(f'<button type="button" data-val="{k}" aria-pressed="false">{e(n)} <span class="count">{dem_tt[k]}</span></button>' for k, n in TRANG_THAI if dem_tt[k]) + '</div>')
    dem_nam = {k: sum(1 for a in ACTIVITIES if nhom_nam(a[0]) == k) for k, _ in NHOM_NAM}
    nam = ('<div class="filter" data-for="act-list" data-key="year" role="group" aria-label="Lọc theo năm"><span class="filter-label">Năm</span>'
           '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
           + ''.join(f'<button type="button" data-val="{k}" aria-pressed="false">{e(n)} <span class="count">{dem_nam[k]}</span></button>' for k, n in NHOM_NAM) + '</div>')
    so_cm = sum(1 for a in pubs if chi_muc(a))
    cmuc = ('<div class="filter" data-for="act-list" data-key="index" role="group" aria-label="Lọc theo chỉ mục"><span class="filter-label">Chỉ mục</span>'
            '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
            f'<button type="button" data-val="scie-scopus" aria-pressed="false">SCIE, Scopus <span class="count">{so_cm}</span></button></div>')
    so_bp = sum(1 for a in pubs if 'Best Paper' in a[4])
    giai = ('<div class="filter" data-for="act-list" data-key="award" role="group" aria-label="Lọc theo giải thưởng"><span class="filter-label">Giải thưởng</span>'
            '<button type="button" data-val="all" aria-pressed="true">Tất cả</button>'
            f'<button type="button" data-val="best-paper" aria-pressed="false">Best Paper Award <span class="count">{so_bp}</span></button></div>')
    chu_thich = '<p class="field-note">' + ' · '.join(f'<strong>{n}</strong>: {e(FIELD_NAME[k])}' for k, n in FIELDS[:4]) + '</p>'
    body += section(loai + linh_vuc + tthai + nam + cmuc + giai + chu_thich + activity_list(ACTIVITIES, 'act-list'))
    body += cta('Muốn cùng thực hiện một đề tài?', 'Lab sẵn sàng hợp tác với trường, viện và doanh nghiệp.')
    out('hoat-dong.html', page('hoat-dong.html', 'Công bố và đề tài', 'Công bố khoa học, đề tài nghiên cứu và kết quả đào tạo của các thành viên Pitech Lab.', 'activity', body))


def field(name, label, kind='text', required=True, opts=None, full=False, ph=''):
    req = ' required' if required else ''
    star = ' *' if required else ''
    if kind == 'select':
        o = ''.join(f'<option>{e(x)}</option>' for x in opts)
        ctl = f'<select id="f-{name}" name="{name}" data-label="{e(label)}"{req}><option value="">Chọn</option>{o}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea id="f-{name}" name="{name}" data-label="{e(label)}" placeholder="{e(ph)}"{req}></textarea>'
    else:
        auto = {'email': 'email', 'tel': 'tel'}.get(kind, 'off' if name not in ('ho_ten',) else 'name')
        ctl = f'<input id="f-{name}" name="{name}" type="{kind}" autocomplete="{auto}" data-label="{e(label)}" placeholder="{e(ph)}"{req}>'
    return f'<div class="field"><label for="f-{name}">{e(label)}{star}</label>{ctl}</div>'


def build_internship():
    body = page_hero('Thực tập tại Pitech Lab', 'Sinh viên tham gia dự án thật về web, AI và dữ liệu theo lộ trình 8–12 tuần, có mentor kỹ thuật theo dõi hằng tuần.',
                     [('index.html', 'Trang chủ'), (None, 'Thực tập')], '<div class="actions"><a class="btn btn-primary" href="#dang-ky">Đăng ký thực tập</a></div>')
    body += section(head('Vị trí thực tập') + minh_hoa('thuc-tap-nhom-du-an', 'Sơ đồ sáu vị trí thực tập AI và Dữ liệu, Backend, Frontend, Full-stack, Kiểm thử, Thiết kế UI/UX cùng làm một dự án thật; mentor kỹ thuật đặt nhiệm vụ và review hằng tuần trong 8–12 tuần.', cls='minh-hoa--dau') + cards([
        ('', 'AI và Dữ liệu', 'Xử lý dữ liệu, thử nghiệm mô hình, đánh giá kết quả; tham gia các thí nghiệm về tìm kiếm ảnh, hệ gợi ý, agent.', None, ['Python', 'PyTorch', 'Đánh giá mô hình']),
        ('', 'Backend', 'Thiết kế API, cơ sở dữ liệu và luồng nghiệp vụ cho WebDoc Genadata và PoseAI.', None, ['Java Spring Boot', 'Node.js', 'SQL']),
        ('', 'Frontend', 'Xây giao diện, tối ưu trải nghiệm và làm việc với API thật.', None, ['React', 'Vue', 'HTML/CSS']),
        ('', 'Full-stack', 'Nối giao diện, dịch vụ và cơ sở dữ liệu trong một sản phẩm hoàn chỉnh.', None, ['React', 'API', 'Docker']),
        ('', 'Kiểm thử', 'Viết test case, kiểm thử chức năng, phân quyền và AI; quản lý lỗi theo quy trình.', None, ['Test case', 'Kiểm thử hồi quy']),
        ('', 'Thiết kế UI/UX', 'Wireframe, prototype và hệ thống giao diện nhất quán.', None, ['Figma', 'User flow']),
    ]), mist=True)
    body += section('<div class="split"><div>' + head('Từ đăng ký đến nhiệm vụ đầu tiên') + '</div><div>' + steps([
        ('Gửi thông tin', 'Điền form, chọn vị trí và gửi CV hoặc GitHub nếu có.'),
        ('Sàng lọc hồ sơ', 'Lab xem nền tảng kỹ thuật, mục tiêu và thời gian có thể tham gia.'),
        ('Trao đổi kỹ thuật', 'Trao đổi ngắn với mentor để thống nhất vị trí và đầu ra.'),
        ('Nhận dự án', 'Nhận tài liệu, nhiệm vụ đầu tiên và lịch review hằng tuần.'),
    ]) + '</div></div>')
    form = f'''<form class="form card" data-mailto="{LAB_MAIL}" data-subject="Đăng ký thực tập Pitech Lab">
<div class="row">{field('ho_ten', 'Họ và tên')}{field('email', 'Email', 'email')}</div>
<div class="row">{field('dien_thoai', 'Số điện thoại', 'tel')}{field('vi_tri', 'Vị trí', 'select', opts=['AI và Dữ liệu', 'Backend', 'Frontend', 'Full-stack', 'Kiểm thử', 'Thiết kế UI/UX'])}</div>
<div class="row">{field('truong', 'Trường hoặc đơn vị')}{field('nganh', 'Ngành học', required=False)}</div>
{field('cv', 'Link CV, portfolio hoặc GitHub', 'url', required=False, ph='https://')}
{field('muc_tieu', 'Mục tiêu thực tập và kỹ năng hiện có', 'textarea')}
<div><button class="btn btn-primary" type="submit">Soạn email đăng ký</button></div>
<p class="form-hint">Trang không lưu dữ liệu. Nút trên mở ứng dụng email của bạn với nội dung điền sẵn, gửi tới {LAB_MAIL}.</p>
<p class="form-status" role="status"></p></form>'''
    body += section('<div class="narrow">' + head('Đăng ký thực tập') + form + '</div>', mist=True, id='dang-ky')
    out('thuc-tap.html', page('thuc-tap.html', 'Thực tập', 'Chương trình thực tập 8–12 tuần tại Pitech Lab: AI và dữ liệu, backend, frontend, full-stack, kiểm thử, UI/UX.', 'about', body))


def build_contact():
    body = page_hero('Liên hệ', 'Hợp tác nghiên cứu, demo sản phẩm, đăng ký khóa học hoặc thực tập: để lại thông tin, Lab sẽ phản hồi.',
                     [('index.html', 'Trang chủ'), (None, 'Liên hệ')])
    topics = ['Đăng ký khóa học', 'Hợp tác nghiên cứu', 'Demo sản phẩm', 'Thực tập', 'Khác']
    form = f'''<form class="form card" data-mailto="{LAB_MAIL}" data-subject="Liên hệ Pitech Lab">
<div class="row">{field('ho_ten', 'Họ và tên')}{field('email', 'Email', 'email')}</div>
<div class="row">{field('dien_thoai', 'Số điện thoại', 'tel', required=False)}{field('chu_de', 'Chủ đề', 'select', opts=topics)}</div>
{field('khoa_hoc', 'Khóa học quan tâm', 'select', required=False, opts=[c['short'] for c in COURSES] + ['Tư vấn lộ trình', 'Mở lớp cho đơn vị'])}
{field('noi_dung', 'Nội dung', 'textarea')}
<div><button class="btn btn-primary" type="submit">Soạn email gửi Lab</button></div>
<p class="form-hint">Trang không lưu dữ liệu. Nút trên mở ứng dụng email của bạn với nội dung điền sẵn, gửi tới {LAB_MAIL}.</p>
<p class="form-status" role="status"></p></form>'''
    info = f'''<ul class="contact-list">
<li><b>Email</b><a href="mailto:{LAB_MAIL}">{LAB_MAIL}</a></li>
<li><b>Điện thoại</b><a href="tel:{LAB_PHONE_TEL}">{LAB_PHONE}</a></li>
<li><b>Địa chỉ</b>Pitech Lab (Innotech Solutions)<br>{LAB_ADDR}</li></ul>'''
    body += section(f'<div class="split"><div>{head("Thông tin liên hệ")}{info}</div><div>{form}</div></div>')
    out('contact.html', page('contact.html', 'Liên hệ', 'Liên hệ Pitech Lab: hợp tác nghiên cứu, demo sản phẩm, đăng ký khóa học và thực tập.', 'contact', body))


def build_404():
    body = section('<div class="narrow"><span class="kicker">Lỗi 404</span><h1 style="margin:8px 0 16px">Không tìm thấy trang</h1>'
                   '<p class="lead">Trang bạn mở không có hoặc đã chuyển chỗ.</p><div class="actions"><a class="btn btn-primary" href="index.html">Về trang chủ</a>'
                   '<a class="btn btn-ghost" href="khoa-hoc.html">Xem khóa học</a></div></div>')
    out('404.html', page('404.html', 'Không tìm thấy trang', 'Trang không tồn tại.', '', body))


def build_redirects():
    out('genadata.html', redirect('webdoc.html', 'WebDoc Genadata'))
    out('dao-tao.html', redirect('khoa-hoc.html', 'Khóa học'))
    out('khoa-hoc-tinh-toan-mem.html', redirect('khoa-hoc-logic-mo.html', 'Logic mờ và các mở rộng'))
    out('training-software-development.html', redirect('thuc-tap.html', 'Thực tập'))
    out('blog.html', redirect('hoat-dong.html', 'Công bố và đề tài'))
    out('blog-detail.html', redirect('hoat-dong.html', 'Công bố và đề tài'))


if __name__ == '__main__':
    for f in (build_index, build_research, build_products, build_webdoc, build_poseai, build_face, build_courses,
              build_about, build_team, build_partners, build_activity, build_internship, build_events, build_contact, build_404, build_redirects):
        f()
    # Mã phiên bản = băm toàn bộ nội dung trang, CSS, JS. Ghi vào từng trang và tệp phien-ban.txt;
    # js/bao-ve.js so hai giá trị để tải lại khi trình duyệt còn giữ bản cũ.
    import hashlib
    h = hashlib.sha1()
    for name in sorted(OUT): h.update(OUT[name].encode())
    for d in ('css', 'js'):
        for f in sorted(os.listdir(os.path.join(ROOT, d))):
            h.update(open(os.path.join(ROOT, d, f), 'rb').read())
    pb = h.hexdigest()[:12]
    for name in OUT: OUT[name] = OUT[name].replace('__PHIEN_BAN__', pb)
    open(os.path.join(ROOT, 'phien-ban.txt'), 'w').write(pb + '\n')
    for name, html in OUT.items():
        with open(os.path.join(ROOT, name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(html)
    print(f'Đã sinh {len(OUT)} trang:', ', '.join(sorted(OUT)))
