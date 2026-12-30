"""Nội dung các khóa học. Nguồn: đề cương các học phần (Khoa Công nghệ, Trường Đại học Intracom)
và bộ tài liệu Tiền xử lý dữ liệu do TS. Ngô Hoàng Huy biên soạn cho Pitech Lab."""

COURSES = [
  dict(
    slug='khoa-hoc-toan.html', num='01', short='Ngôn ngữ Toán học cho AI',
    title='Ngôn ngữ Toán học cho AI: từ Giải tích, Đại số tuyến tính đến Toán tài chính',
    lead='Ba học phần đi qua Giải tích, Đại số tuyến tính, Logic, Lý thuyết đồ thị, Tối ưu, Xác suất – Thống kê và Toán cho AI, kết thúc bằng Toán tài chính. Mục tiêu là đọc hiểu được công thức trong mô hình và bài báo, rồi tự tính lại được bằng Python.',
    card='Giải tích, Đại số tuyến tính, đồ thị, tối ưu, xác suất – thống kê, Toán cho AI và Toán tài chính.',
    audience='Sinh viên năm đầu, người chuyển sang AI và Khoa học dữ liệu, kỹ sư muốn hiểu toán phía sau mô hình',
    facts=[('Cấu trúc', '3 học phần, 9 chương'), ('Hình thức', 'Lý thuyết, bài tập, thực hành Python'), ('Đánh giá', 'Kiểm tra từng chương và bài thi cuối'), ('Học trước', 'Không yêu cầu')],
    why=[
      ('Gradient và ma trận Hessian', 'Cách mạng nơ-ron học: Gradient Descent và các thuật toán tối ưu.'),
      ('Không gian vector, chuẩn, tích vô hướng', 'Embedding, độ tương đồng cosine, tìm kiếm ngữ nghĩa và RAG.'),
      ('Trị riêng, SVD, PCA', 'Giảm chiều, nén ảnh, hệ gợi ý.'),
      ('Đồ thị, BFS, DFS, Dijkstra', 'Mạng xã hội, đồ thị tri thức, lập kế hoạch cho tác tử.'),
      ('Xác suất có điều kiện, Bayes', 'Phân loại, mô hình ngôn ngữ dự đoán token tiếp theo.'),
      ('Kiểm định, hồi quy, VaR, Monte Carlo', 'Đánh giá mô hình, kiểm định A/B, đo rủi ro tài chính.'),
    ],
    modules=[
      ('Học phần 1. Giải tích và Đại số tuyến tính', '', [
        'Các tập số và số phức; ánh xạ, hàm số; dãy số, chuỗi số và giới hạn theo ngôn ngữ epsilon–delta',
        'Đạo hàm, vi phân, khảo sát cực trị và tối ưu hàm một biến; nguyên hàm và tích phân một lớp',
        'Hàm nhiều biến: đạo hàm riêng, vi phân toàn phần, quy tắc dây chuyền, gradient, đạo hàm theo hướng, ma trận Hessian',
        'Cực trị và tối ưu hàm nhiều biến; giới thiệu Gradient Descent; tích phân kép và tích phân ba lớp',
        'Không gian vector, độc lập tuyến tính, cơ sở và số chiều; metric, chuẩn, tích vô hướng, trực giao',
        'Ánh xạ tuyến tính và ma trận; hệ phương trình, khử Gauss, hạng và định lý hạng – số chiều',
        'Bốn không gian cơ bản của ma trận (theo Gilbert Strang); định thức, trị riêng, vector riêng; ma trận Hermitian và Unitary',
      ]),
      ('Học phần 2. Toán rời rạc và Toán cho AI', '', [
        'Logic mệnh đề, vị từ, lượng từ và suy luận; tập hợp, quan hệ, ánh xạ',
        'Số học: chia hết, số nguyên tố, thuật toán Euclid; hệ đếm và phép toán modulo dùng trong mật mã',
        'Đại số Boolean, cổng logic, mạch tổ hợp (bộ cộng, bộ chọn); quy nạp và đệ quy',
        'Tổ hợp; đồ thị, đường đi, chu trình, cây; BFS, DFS, Dijkstra, cây khung nhỏ nhất',
        'Không gian mẫu, biến cố, biến ngẫu nhiên rời rạc và kỳ vọng',
        'Toán cho AI: phân rã trị riêng, SVD, PCA; khoảng cách Euclidean, Manhattan, Cosine',
        'Embedding, Vector Database, tìm láng giềng gần nhất (KNN, ANN); hàm mất mát, Gradient Descent; neuron nhân tạo',
      ]),
      ('Học phần 3. Xác suất, Thống kê và Toán tài chính', '', [
        'Xác suất có điều kiện, công thức xác suất đầy đủ và công thức Bayes',
        'Đại lượng ngẫu nhiên, kỳ vọng, phương sai; các phân phối Bernoulli, nhị thức, Poisson, đều, mũ, chuẩn',
        'Hiệp phương sai, hệ số tương quan; luật số lớn và định lý giới hạn trung tâm',
        'Thống kê mô tả; ước lượng điểm và khoảng; kiểm định một mẫu, hai mẫu, p-value, chi bình phương',
        'Tương quan và hồi quy tuyến tính bằng bình phương tối thiểu; thực hành với pandas, SciPy',
        'Giá trị thời gian của tiền, dòng tiền, niên kim, NPV, IRR; danh mục đầu tư Markowitz',
        'Chuỗi thời gian tài chính, ARIMA; độ biến động, Value at Risk, CVaR; mô phỏng Monte Carlo',
      ]),
    ],
    outcome='Đọc và tự kiểm chứng được các công thức nền tảng của học máy; tính toán được trên Python các bài toán tối ưu, giảm chiều, tìm kiếm vector, kiểm định thống kê và đo rủi ro.',
  ),
  dict(
    slug='khoa-hoc-phan-tich-du-lieu.html', num='02', short='Phân tích dữ liệu chuyên sâu',
    title='Phân tích dữ liệu chuyên sâu: dữ liệu, tiền xử lý, độ đo và phân cụm',
    lead='Kiến thức và kỹ năng nền tảng để làm việc với dữ liệu thật: hiểu từng loại dữ liệu, làm sạch và biến đổi, chọn đúng độ đo khoảng cách, rồi phân cụm để tìm cấu trúc ẩn và hỗ trợ các mô hình phía sau.',
    card='Loại dữ liệu, tiền xử lý, Grouping và toán tử Window, độ đo khoảng cách – tương tự, phân cụm và ứng dụng.',
    audience='Người làm phân tích dữ liệu, sinh viên CNTT và Khoa học dữ liệu, kỹ sư chuẩn bị dữ liệu cho học máy',
    facts=[('Cấu trúc', '4 chương, có bài tập lập trình'), ('Công cụ', 'Python, pandas, scikit-learn'), ('Dữ liệu thực hành', 'Wine, Breast Cancer, MovieLens 100K'), ('Học trước', 'Python cơ bản; nên học Khóa 01')],
    why=[],
    modules=[
      ('Chương 1. Dữ liệu trong học máy', '', [
        'Phân biệt dữ liệu và tri thức; dữ liệu thô và dữ liệu đặc trưng',
        'Theo cấu trúc: có cấu trúc, không cấu trúc, bán cấu trúc (JSON, XML), Big Data, đa phương thức, metadata',
        'Theo giá trị: số, phân loại, thứ tự, chuỗi thời gian, vector, chuỗi tuần tự, không gian, đồ thị; có nhãn và không nhãn',
        'Đặc điểm cần xử lý: miền giá trị khác biệt, sai sót, thiếu, mất cân bằng, tương quan',
        'Dữ liệu IoT, dữ liệu log, dữ liệu mạng xã hội: đặc điểm, thách thức, kỹ thuật xử lý',
        'Vector embedding cho văn bản, ảnh, âm thanh, chuỗi thời gian, mạng xã hội; đa tạp dữ liệu và PCA, t-SNE, UMAP, Isomap',
      ]),
      ('Chương 2. Tiền xử lý dữ liệu', '', [
        'Mục tiêu và nguyên tắc: toàn vẹn, phù hợp, hiệu quả, luôn đánh giá chất lượng sau từng bước',
        'Làm sạch, chuẩn hóa định dạng, xử lý giá trị thiếu và ngoại lệ (IQR, z-score); Min-Max, z-score; cân bằng dữ liệu bằng SMOTE',
        'Grouping và Aggregation: các kiểu nhóm, hàm tổng hợp, nhóm để điều chỉnh phân bố dữ liệu',
        'Toán tử Window: cửa sổ trượt, cửa sổ mở rộng, trung bình động có trọng số, EMA, cửa sổ thích ứng',
        'Tạo đặc trưng bằng cửa sổ và tích chập cho chuỗi thời gian, ảnh, văn bản, âm thanh; so sánh Grouping với Window',
      ]),
      ('Chương 3. Độ đo khoảng cách và độ đo tương tự', '', [
        'Tính chất metric; quan hệ giữa khoảng cách và độ tương tự',
        'Với vector: Euclidean, Manhattan, Minkowski, Mahalanobis; Cosine, Pearson',
        'Đo sai số giữa hai vector: RMSE, MAE, MAPE, chỉ số R² (ví dụ trên MovieLens 100K)',
        'Với chuỗi: LCS, Edit Distance, Dynamic Time Warping; với tập hợp: Jaccard, Hausdorff; Entropy',
        'Khoảng cách giữa các nút trên đồ thị, giữa văn bản, giữa các phân phối xác suất',
        'Độ đo hỗn hợp, kết hợp nhiều độ đo, độ đo trên đa tạp dữ liệu và độ đo học được',
      ]),
      ('Chương 4. Phân cụm và ứng dụng', '', [
        'Phân cụm có tâm: K-Means, Fuzzy C-Means, mô hình hỗn hợp Gaussian (GMM); phân cụm theo mật độ DBSCAN',
        'Đánh giá phân cụm: Silhouette, Davies-Bouldin, Calinski-Harabasz; chọn số cụm và tham số',
        'Vẽ chân dung khách hàng: phân cụm, diễn giải từng nhóm và đề xuất chiến lược kinh doanh',
        'Phân cụm trước, phân lớp sau để tăng độ chính xác; so sánh với mô hình tổng quát',
        'Phân cụm để làm sạch dữ liệu và phát hiện ngoại lệ',
      ]),
    ],
    projects=[
      ('Chân dung khách hàng trên tập Wine', '178 mẫu, 13 đặc trưng. Chuẩn hóa, PCA, chạy K-Means, Fuzzy C-Means, GMM và DBSCAN, so sánh ba chỉ số đánh giá, diễn giải từng cụm thành nhóm khách hàng và đề xuất chiến lược.'),
      ('Phân cụm để tăng độ chính xác phân lớp trên tập Breast Cancer', '569 mẫu, 30 đặc trưng. Huấn luyện SVM tổng quát làm mốc, rồi huấn luyện SVM riêng cho từng cụm và so sánh độ chính xác.'),
    ],
    outcome='Tự chọn được cách tiền xử lý, độ đo và thuật toán phân cụm phù hợp với từng loại dữ liệu, đánh giá được kết quả bằng chỉ số và diễn giải được ý nghĩa cho người ra quyết định.',
  ),
  dict(
    slug='khoa-hoc-hoc-may.html', num='03', short='Học máy, Học sâu và LLM',
    title='Học máy, Học sâu và Mô hình ngôn ngữ lớn: kiến thức và kỹ năng nền tảng',
    lead='Đi từ hồi quy, phân lớp và học không giám sát, qua mạng nơ-ron sâu và mô hình sinh, đến cách một mô hình ngôn ngữ lớn được xây dựng, tinh chỉnh và đưa vào ứng dụng. Chú trọng chạy lại và chỉnh sửa mã nguồn mở.',
    card='Học máy cơ bản, học sâu, mô hình sinh, xử lý ngôn ngữ tự nhiên, xây dựng và ứng dụng LLM.',
    audience='Sinh viên CNTT, AI và Khoa học dữ liệu; kỹ sư phần mềm chuyển sang làm AI',
    facts=[('Cấu trúc', '4 học phần'), ('Công cụ', 'scikit-learn, PyTorch, Hugging Face, Ollama'), ('Thực hành', 'Huấn luyện mô hình nhỏ từ đầu, tinh chỉnh LoRA'), ('Học trước', 'Khóa 01 và 02, Python')],
    why=[],
    modules=[
      ('Học phần 1. Nhập môn Học máy và Học sâu', '', [
        'Bài toán và quy trình học máy; tiền xử lý dữ liệu, đặc trưng',
        'Hồi quy tuyến tính, hồi quy logistic, gradient descent, điều chuẩn; kNN, cây quyết định, SVM',
        'Đánh giá mô hình: độ đo, quá khớp, kiểm định chéo, chọn siêu tham số',
        'Học tập hợp (rừng ngẫu nhiên, boosting); phân cụm, giảm chiều, phát hiện bất thường',
        'Mạng nơ-ron, lan truyền ngược, huấn luyện mạng sâu với PyTorch; CNN, RNN, LSTM; giới thiệu Transformer và học chuyển giao',
      ]),
      ('Học phần 2. Học sâu nâng cao và Mô hình sinh', '', [
        'Tối ưu hóa và chính quy hóa mạng sâu; CNN, RNN, Transformer, Vision Transformer',
        'Học biểu diễn và học tự giám sát',
        'Mô hình sinh: VAE, GAN, mô hình khuếch tán',
        'Tinh chỉnh mô hình tiền huấn luyện; sinh ảnh từ văn bản; mô hình sinh đa phương thức',
        'Đánh giá mô hình sinh, dữ liệu tổng hợp, bản quyền và deepfake',
      ]),
      ('Học phần 3. Các mô hình ngôn ngữ lớn', '', [
        'Nguyên lý dự đoán token tiếp theo; token hóa, embedding, cửa sổ ngữ cảnh, Transformer, cơ chế chú ý, RLHF',
        'Phân loại mô hình: encoder, decoder, encoder – decoder; mô hình đóng, mô hình mở, chạy cục bộ; MoE, VLM, SLM',
        'Quy trình 5 giai đoạn: tiền huấn luyện, SFT, căn chỉnh (DPO, PPO, GRPO), LoRA, gọi công cụ kèm suy luận',
        'Dữ liệu, giấy phép, hạ tầng GPU và ước tính chi phí',
        'Huấn luyện mô hình khoảng 64 triệu tham số từ đầu theo mã nguồn mở MiniMind; tinh chỉnh LoRA, QLoRA với Hugging Face',
        'Lượng tử hóa, chưng cất; chạy LLM cục bộ bằng Ollama, llama.cpp, LM Studio',
        'Prompt, tham số sinh, đầu ra có cấu trúc; RAG với FAISS, Chroma, tìm kiếm lai, xếp hạng lại; chống ảo giác',
      ]),
      ('Học phần 4. Xử lý ngôn ngữ tự nhiên', '', [
        'Tiền xử lý văn bản, token và chi phí sử dụng AI; biểu diễn văn bản và mô hình ngôn ngữ',
        'Phân lớp, trích xuất thông tin, tóm tắt, hỏi đáp; taxonomy và ontology',
        'Phân đoạn theo ngữ nghĩa, phát hiện trùng lặp ngữ nghĩa giữa hai văn bản',
        'Chatbot, trợ lý ảo, truy vấn dữ liệu bằng ngôn ngữ tự nhiên, hỏi đáp trên tài liệu',
      ]),
    ],
    outcome='Giải được bài toán học máy trên dữ liệu thật, hiểu và chạy lại được mã nguồn của các bài báo học sâu, tự tinh chỉnh và triển khai một mô hình ngôn ngữ mở cho ứng dụng của mình.',
  ),
  dict(
    slug='khoa-hoc-ai-thuc-chien.html', num='04', short='AI thực chiến cho người đi làm',
    title='AI thực chiến cho người đi làm',
    lead='Khóa học phối hợp cùng Trung tâm đào tạo EverLearn, dành cho cán bộ, công chức, nhân viên văn phòng, giảng viên, giáo viên và chủ doanh nghiệp nhỏ. Không cần biết lập trình; mỗi học viên mang một bài toán thật của mình vào lớp.',
    card='Prompt, tạo hình ảnh, audio, video, báo cáo, slide, trợ lý AI cá nhân và tự động hóa công việc. Không cần lập trình.',
    audience='Người đi làm không chuyên CNTT',
    facts=[('Thời lượng', '10 buổi × 120 phút'), ('Kèm theo', '10 giờ mentoring cá nhân'), ('Mở đầu', 'Buổi demo miễn phí 60–90 phút'), ('Kết thúc', 'Buổi đánh giá project 90 phút')],
    why=[],
    modules=[
      ('Buổi demo miễn phí', '60–90 phút', ['Bức tranh tổng thể về AI và trải nghiệm trực tiếp các công cụ']),
      ('10 buổi thực hành', 'Mỗi buổi 120 phút', [
        'Kỹ thuật prompt',
        'Tạo poster, hình ảnh, infographic',
        'Tạo audio và video',
        'Soạn biên bản, báo cáo',
        'Làm slide trình bày',
        'NotebookLM và tri thức nội bộ',
        'Trợ lý AI cá nhân',
        'Tự động hóa công việc',
        'Rủi ro và đạo đức khi dùng AI',
      ]),
      ('10 giờ mentoring cá nhân', 'Theo lịch của học viên', ['Hỗ trợ bài tập, tư vấn prompt và cách đưa AI vào công việc của từng người']),
      ('Buổi đánh giá project', '90 phút', ['Mỗi học viên trình bày bài toán thật, demo giải pháp AI và nhận phản biện từ giảng viên']),
    ],
    outcome='Tự dùng được các công cụ AI phổ biến cho công việc hằng ngày, có một giải pháp AI cho bài toán thật của mình và biết các rủi ro cần tránh.',
    note='Lab cũng có khóa Lập trình và Huấn luyện AI dành cho học sinh tiểu học và trung học cơ sở. Liên hệ để nhận chương trình chi tiết.',
  ),
  dict(
    slug='khoa-hoc-ky-su-ai.html', num='05', short='Kỹ sư AI: Agent, AgentOps, WebAI',
    title='Kỹ sư AI: AI Agent, AgentOps và WebAI',
    lead='Học viên xây hệ thống AI trên bài toán thật của doanh nghiệp, dưới sự hướng dẫn của mentor. Toàn bộ bài tập chạy trên WebDoc Genadata, nền tảng quản lý tài liệu của Lab. Đầu ra là sản phẩm chạy được, bộ kiểm thử và tài liệu kiến trúc.',
    card='Xây agent và hệ nhiều agent, vận hành an toàn trong production, đưa AI vào ứng dụng web. Học trên hệ thống thật.',
    audience='Lập trình viên, sinh viên năm cuối, kỹ sư muốn làm sản phẩm AI',
    facts=[('Thời lượng', 'Khoảng 8 tuần, 4 bài tập lớn'), ('Nền tảng thực hành', 'WebDoc Genadata'), ('Hình thức', 'Dự án có mentor'), ('Học trước', 'Lập trình web hoặc Python; nên học Khóa 06')],
    why=[
      ('AI Agent', 'Đầu ra có cấu trúc, RAG có trích dẫn, ReAct, điều phối công cụ, bộ nhớ hội thoại, MCP server và client, GraphRAG, RAG tự đánh giá và sửa lỗi.'),
      ('AgentOps', 'Ghi vết từng bước, cổng CI đánh giá hành trình agent, định tuyến theo chi phí, cache ngữ nghĩa, proxy che dữ liệu cá nhân, người duyệt trước thao tác ghi.'),
      ('WebAI', 'Nối giao diện React, dịch vụ Java Spring Boot và dịch vụ AI Python; cơ chế trả lời câu hỏi động theo ngữ cảnh; cổng dữ liệu kế thừa phân quyền RBAC/ABAC; bóc tách tài liệu vào cơ sở dữ liệu có kiểm duyệt.'),
    ],
    modules=[
      ('Bài tập 1. Hệ tích hợp Agent trả lời theo ngữ cảnh', '2 ngày', ['Nối WebDoc với dịch vụ Python', 'Trả lời câu hỏi động: dựng cách tính, chạy trong vùng xử lý biệt lập', 'Cổng dữ liệu có phân quyền', 'Vòng lặp agent: định tuyến, lập kế hoạch, viết mã, phản biện, tổng hợp']),
      ('Bài tập 2. Nền tảng Agentic AI', '3 tuần', ['12 dự án, mỗi dự án chứng minh một năng lực cần cho môi trường thật', 'Quyết định dùng một agent hay nhiều agent bằng số đo, không bằng sơ đồ']),
      ('Bài tập 3. Bóc tách tài liệu thành cơ sở dữ liệu', '2 tuần', ['Nạp lô bản vẽ kỹ thuật và ảnh hồ sơ, làm rõ ảnh cũ mờ', 'Trích xuất có cấu trúc, liên kết nhiều tài liệu, sửa lỗi tiếng Việt, phát hiện trùng', 'Đưa vào cơ sở dữ liệu có kiểm duyệt']),
      ('Bài tập 4. Hạ tầng Agent và RAG nâng cao', '3 tuần', ['Lắp ráp ngữ cảnh động', 'Tìm kiếm lai và xếp hạng lại', 'Bộ nhớ ba tầng; nhóm agent có kiểu dữ liệu chặt', 'Harness tự tối ưu bằng vòng lặp AI']),
    ],
    principles=['Agent kế thừa đúng quyền của người dùng', 'AI chỉ đề xuất, người có thẩm quyền quyết định', 'Dữ liệu nghiệp vụ chỉ đọc', 'Mọi thao tác ghi phải qua người duyệt'],
    competencies=[
      ('Xây dựng ứng dụng AI', 'LLM, RAG, agentic workflow, context engineering; bộ đánh giá và vòng phân tích lỗi.'),
      ('Kỹ thuật phần mềm', 'Kiến trúc, kiểm thử, chi phí, độ tin cậy, bảo mật, quyền riêng tư; mỗi đánh đổi có hồ sơ quyết định kiến trúc.'),
      ('Điều khiển AI coding agent', 'Quản lý ngữ cảnh, đặc tả rõ, đưa bộ kiểm chứng để agent tự khép vòng, không cho agent chạm dữ liệu thật.'),
      ('Định hình sản phẩm', 'Hiểu nghiệp vụ và mục tiêu khách hàng, chọn phạm vi MVP, nêu rõ cái gì nằm ngoài phạm vi.'),
    ],
    outcome='Một hệ thống AI chạy được trên nền tảng thật, kèm bộ kiểm thử, hồ sơ quyết định kiến trúc và bằng chứng cho từng nhóm năng lực theo bản đồ kỹ năng AI Engineering của Andrew Ng và DeepLearning.AI.',
  ),
  dict(
    slug='khoa-hoc-agentic-ai.html', num='06', short='Agentic AI và Hệ đa tác tử',
    title='Agentic AI và Hệ đa tác tử: lập trình tác nhân với LLM',
    lead='Xây tác nhân AI vận hành được bằng framework và giao thức thực tế: từ vòng lặp ReAct tự viết, qua MCP, Agent Skills, LangGraph, RAG nâng cao và hệ nhiều agent, đến kiến trúc triển khai, đánh giá và an toàn trong doanh nghiệp.',
    card='Agent và workflow, MCP, Agent Skills, LangGraph, RAG nâng cao, bộ nhớ, hệ đa agent, đánh giá và an toàn.',
    audience='Kỹ sư và sinh viên đã nắm LLM cơ bản, muốn đưa tác nhân AI vào sản phẩm',
    facts=[('Cấu trúc', '3 chương, đồ án nhóm'), ('Công cụ', 'LLM API, mô hình mở, MCP, LangGraph'), ('Đánh giá', 'Thực hành giữa kỳ và seminar đồ án'), ('Học trước', 'Khóa 03')],
    why=[],
    modules=[
      ('Chương 1. Nền tảng lập trình tác nhân với LLM', '', [
        'Agent và workflow, mức độ tự chủ; nguyên tắc thử một agent trước khi dùng nhiều agent',
        'API của LLM; đầu ra có cấu trúc (JSON schema, Pydantic); mô hình mở chạy cục bộ',
        'Context engineering và ngân sách ngữ cảnh; gọi công cụ',
        'Mẫu thiết kế: ReAct, lập kế hoạch – thực thi, tự phản tư, định tuyến',
        'Thực hành: tự viết vòng lặp ReAct và bộ lắp ráp ngữ cảnh có báo cáo ngân sách',
      ]),
      ('Chương 2. Framework, MCP, Skill, RAG nâng cao và hệ đa agent', '', [
        'Hệ sinh thái: coding agent, agent cá nhân, copilot nhúng, low-code, SDK pro-code (LangGraph, OpenAI Agents SDK, Claude Agent SDK, Google ADK, Microsoft Agent Framework)',
        'MCP: host – client – server; tools, resources, prompts; JSON-RPC 2.0; tự viết server và client, kiểm tra bằng MCP Inspector; so sánh với A2A',
        'Chuẩn Agent Skills (SKILL.md, scripts, references), nạp lũy tiến, phân biệt skill – tool – MCP – AGENTS.md',
        'LangGraph: đồ thị trạng thái, checkpoint, con người duyệt',
        'RAG nâng cao: BM25 + vector, RRF, xếp hạng lại, GraphRAG, RAG tự sửa; đo Recall@k, nDCG',
        'Bộ nhớ ba tầng (working, episodic, semantic); hệ đa agent bàn giao có kiểu dữ liệu, đối chứng với một agent + skill',
      ]),
      ('Chương 3. Triển khai tác nhân trong doanh nghiệp', '', [
        'Kiến trúc tham chiếu 5 lớp: dữ liệu – tri thức, ngữ cảnh – nền tảng agent – quản trị agent – quyết định; bảo vệ dữ liệu và tuân thủ',
        'Tổ chức cổng MCP, danh mục, phân quyền, nhật ký; thư viện skill có phiên bản và quy trình duyệt',
        'Đánh giá: bộ chấm điểm ba phần (tập phát triển, tập kiểm tra độc lập, tập an toàn), đánh giá hành trình, cổng CI',
        'Agent harness: vòng lặp, công cụ, quản lý ngữ cảnh, giới hạn thời gian và chi phí, tự kiểm tra; benchmark tác vụ dài',
        'An toàn: proxy dữ liệu cá nhân, chặn chỉ dẫn độc giữa các agent, quyền tối thiểu, vùng xử lý biệt lập',
        'Cổng mô hình: định tuyến mô hình nhỏ – lớn, cache ngữ nghĩa theo phạm vi quyền, quan sát và chi phí',
      ]),
    ],
    principles=['Framework, prompt và harness thay đổi liên tục; bộ chấm điểm do con người thiết kế mới là tài sản cốt lõi', 'Harness được tách thành cấu hình có phiên bản', 'Luôn thử một agent trước khi dùng nhiều agent'],
    outcome='Thiết kế, xây và đo được một hệ tác nhân AI cho doanh nghiệp: chọn kiến trúc, viết công cụ và MCP server, đánh giá bằng bộ chấm điểm, kiểm soát an toàn và chi phí.',
  ),
]

# Lộ trình gợi ý (thứ tự học)
TRACK = [
  ('01 → 02', 'Nền tảng', 'Toán và dữ liệu'),
  ('03', 'Mô hình', 'Học máy, học sâu, LLM'),
  ('06', 'Tác nhân', 'Agentic AI, đa tác tử'),
  ('05', 'Dự án', 'Kỹ sư AI trên hệ thống thật'),
]

# ---------------------------------------------------------------- Nhóm khóa học
GROUPS = [
    ('hoc-thuat', 'Khóa học cho học thuật', 'Cho học viên cao học, nghiên cứu sinh, giảng viên và kỹ sư nghiên cứu: các công cụ nền tảng (toán, logic mờ, đại số gia tử, học máy) và các định hướng chủ đề nghiên cứu chính của Lab.'),
    ('ky-su', 'Kỹ sư AI, Khoa học dữ liệu và Lập trình', 'Cho sinh viên và kỹ sư muốn làm sản phẩm: phân tích dữ liệu, lập trình tác nhân AI và vận hành hệ thống thật.'),
    ('di-lam', 'AI cho người đi làm', 'Cho người đi làm không chuyên CNTT, không cần biết lập trình.'),
]
GROUP_OF = {'01': 'hoc-thuat', '03': 'hoc-thuat', '07': 'hoc-thuat', '08': 'hoc-thuat', '09': 'hoc-thuat', '10': 'hoc-thuat', '11': 'hoc-thuat',
            '02': 'ky-su', '05': 'ky-su', '06': 'ky-su', '04': 'di-lam'}
GHI_CHU_MOI = 'Đề cương đang hoàn thiện. Lịch mở lớp và thời lượng sẽ thông báo khi đủ học viên; gửi đăng ký quan tâm để Lab liên hệ.'

COURSES += [
  dict(
    slug='khoa-hoc-truy-van-vector.html', num='07',
    short='Nhận dạng và truy vấn đối tượng trên không gian vector',
    title='Nhận dạng và truy vấn đối tượng trên không gian vector: ảnh, văn bản và đa phương thức',
    lead='Khóa học đi từ cách biểu diễn ảnh, văn bản và dữ liệu đa phương thức bằng vector đặc trưng, đến độ đo, chỉ mục tìm kiếm, xếp hạng đa tạp và hợp nhất nhiều đặc trưng. Học viên đọc các bài báo của Lab về truy vấn ảnh y tế và tái lập kết quả trên dữ liệu mở.',
    card='Đặc trưng ảnh, văn bản và đa phương thức; độ đo, chỉ mục vector, xếp hạng đa tạp, hợp nhất đặc trưng, đánh giá mAP.',
    audience='Học viên cao học, nghiên cứu sinh, giảng viên và kỹ sư nghiên cứu về thị giác máy tính và truy vấn thông tin',
    facts=[('Cấu trúc', '3 học phần'), ('Hình thức', 'Lý thuyết, seminar đọc bài báo, thực hành Python'),
           ('Đánh giá', 'Tái lập một bài báo và báo cáo seminar'), ('Học trước', 'Khóa 01 và Khóa 03')],
    why=[('Biểu diễn', 'Trích đặc trưng từ mô hình huấn luyện sẵn cho ảnh, văn bản và đa phương thức; chuẩn hóa và giảm chiều.'),
         ('Tìm kiếm', 'Độ đo Euclid, cosine, Mahalanobis; chỉ mục FAISS, HNSW; tìm Top-K chính xác và xấp xỉ.'),
         ('Xếp hạng và đánh giá', 'Xếp hạng đa tạp, phản hồi liên quan, hợp nhất nhiều đặc trưng; mAP, Precision@K, Recall@K.')],
    modules=[
      ('Học phần 1. Biểu diễn đối tượng bằng vector', '', [
        'Đặc trưng mức thấp của ảnh: màu, kết cấu, hình dạng; chuẩn hóa đặc trưng',
        'Đặc trưng học sâu: CNN (ResNet, EfficientNet), Vision Transformer, DINOv2',
        'Embedding văn bản và mô hình ảnh – văn bản (CLIP) cho truy vấn đa phương thức',
        'Giảm chiều và làm trắng: PCA, whitening; ảnh hưởng tới chất lượng truy vấn',
      ]),
      ('Học phần 2. Độ đo và tìm kiếm', '', [
        'Độ đo khoảng cách và độ tương đồng; học độ đo: Mahalanobis, NCA, học theo bộ ba',
        'Tìm kiếm chính xác và xấp xỉ: k-d tree, IVF, lượng tử hóa tích (PQ), HNSW, thư viện FAISS',
        'Tìm Top-K khi điểm là tổng có trọng số của nhiều khoảng cách; bảo đảm kết quả trùng với quét toàn bộ',
      ]),
      ('Học phần 3. Xếp hạng, hợp nhất và ứng dụng', '', [
        'Xếp hạng đa tạp (Manifold Ranking, EMR) và xếp hạng lại; phản hồi liên quan',
        'Hợp nhất nhiều đặc trưng và nhiều truy vấn; học trọng số hợp nhất',
        'Đánh giá: mAP, Precision@K, Recall@K; nhận dạng tập mở',
        'Ứng dụng: truy vấn ảnh y tế (da liễu, X-quang), tìm kiếm văn bản và RAG',
      ]),
    ],
    outcome='Xây dựng và đánh giá được một hệ truy vấn đối tượng trên không gian vector; đọc, phản biện và tái lập được các bài báo về truy vấn ảnh theo nội dung.',
    note=GHI_CHU_MOI,
  ),
  dict(
    slug='khoa-hoc-he-goi-y-nhom.html', num='08',
    short='Hệ gợi ý nhóm',
    title='Hệ gợi ý và gợi ý nhóm: các loại bài toán, mô hình, đánh giá và gợi ý cho nhiều người',
    lead=('Hệ gợi ý quyết định phần lớn những gì người dùng thấy trên các nền tảng số: sản phẩm, phim, bài hát, khóa học, tin tức, việc làm, điểm đến. '
          'Đằng sau đó là nhiều bài toán khác nhau: dự đoán điểm từ đánh giá tường minh hay xếp hạng từ lượt nhấp, lượt mua; gợi ý món tiếp theo trong một phiên; '
          'dự đoán xác suất nhấp quảng cáo; gợi ý theo ngữ cảnh, địa điểm; gợi ý hai chiều như việc làm, kết bạn; gợi ý cho cả một nhóm người. '
          'Khóa học phân loại các bài toán này theo loại phản hồi, mục tiêu đầu ra, đối tượng nhận gợi ý và dữ liệu sẵn có, '
          'rồi đi qua các họ mô hình chính: lọc cộng tác, phân rã ma trận, học sâu, đồ thị, mô hình chuỗi, học tăng cường và mô hình ngôn ngữ lớn. '
          'Phần gợi ý nhóm dùng các kết quả của nhóm nghiên cứu Lab (độ đo GEAS, khung GEASF, tích phân mờ Choquet) làm ví dụ nghiên cứu.'),
    card='Phân loại bài toán gợi ý (tường minh, ẩn, theo chuỗi, theo ngữ cảnh, hai chiều, nhóm); lọc cộng tác, phân rã ma trận, học sâu, đồ thị, LLM; đánh giá độ chính xác, đa dạng, công bằng.',
    audience='Học viên cao học, nghiên cứu sinh, giảng viên và kỹ sư dữ liệu làm hệ gợi ý hoặc ra quyết định nhóm',
    facts=[('Cấu trúc', '8 học phần'), ('Hình thức', 'Lý thuyết, seminar đọc bài báo, thực hành Python'),
           ('Đánh giá', 'Đồ án một bài toán gợi ý tự chọn trên dữ liệu mở, viết thành báo cáo dạng bài báo'), ('Học trước', 'Khóa 01 và Khóa 12; nên học Khóa 03')],
    why=[('Nhận diện đúng bài toán', 'Phân biệt phản hồi tường minh và ẩn, dự đoán điểm và xếp hạng, gợi ý tĩnh và theo chuỗi, cho một người, hai phía hay cả nhóm; từ đó chọn đúng dữ liệu, mô hình và độ đo đánh giá.'),
         ('Các họ mô hình chính', 'Lọc nội dung, lọc cộng tác, phân rã ma trận, học sâu, đồ thị, mô hình chuỗi, bandit và học tăng cường, LLM; biết điểm mạnh, giới hạn và chi phí của từng họ.'),
         ('Gợi ý có trách nhiệm', 'Không chỉ chính xác: đa dạng, công bằng giữa người dùng và nhà cung cấp, đồng thuận trong nhóm, giải thích được và bảo vệ quyền riêng tư.')],
    modules=[
      ('Học phần 1. Bài toán gợi ý và cách phân loại', '', [
        'Vai trò của hệ gợi ý: thương mại điện tử, phim nhạc, tin tức, giáo dục, tuyển dụng, du lịch, quảng cáo, dịch vụ công',
        'Theo loại phản hồi: tường minh (điểm sao, thích/không thích), ẩn (nhấp, xem, mua, thời gian xem), kết hợp; phản hồi âm và dữ liệu chỉ có lớp dương',
        'Theo đầu ra: dự đoán điểm, gợi ý Top-N, xếp hạng, dự đoán xác suất nhấp (CTR), gợi ý món tiếp theo, gợi ý gói sản phẩm',
        'Theo đối tượng nhận: một người, một nhóm, hai phía (việc làm, kết bạn), nhiều bên liên quan (người dùng, người bán, nền tảng)',
        'Theo dữ liệu và ngữ cảnh: nội dung, đồ thị xã hội và tin cậy, đồ thị tri thức, đa phương thức (ảnh, văn bản), thời gian, địa điểm, phiên làm việc, nhiều miền',
        'Theo cách vận hành: ngoại tuyến theo lô, trực tuyến theo luồng, tương tác qua hội thoại; khởi đầu lạnh với người dùng mới và sản phẩm mới',
      ]),
      ('Học phần 2. Phương pháp nền tảng', '', [
        'Lọc theo nội dung: biểu diễn sản phẩm, hồ sơ người dùng, TF-IDF và vector nhúng',
        'Lọc cộng tác theo người dùng và theo sản phẩm (k-NN); chuẩn hóa ma trận đánh giá, hiệu chỉnh sai lệch',
        'Độ đo tương đồng: cosine, Pearson, Jaccard, MSD; hệ số co theo số bằng chứng; độ đo cho dữ liệu rất thưa như TAJ, UASim và GEAS của Lab',
        'Hệ gợi ý lai, hệ dựa trên luật và dựa trên tri thức; luật kết hợp (người mua A thường mua B)',
        'Xử lý khởi đầu lạnh: hỏi sở thích ban đầu, dùng thông tin nội dung, gợi ý theo độ phổ biến có kiểm soát',
      ]),
      ('Học phần 3. Phân rã ma trận và học từ phản hồi ẩn', '', [
        'Phân rã ma trận cho phản hồi tường minh: SVD, SVD++, NMF, phân rã có thông tin thời gian',
        'Phản hồi ẩn: mức tin cậy theo số lần tương tác, ALS cho phản hồi ẩn, lấy mẫu âm',
        'Học xếp hạng: BPR, hàm mất mát theo điểm, theo cặp và theo danh sách',
        'Máy phân rã (Factorization Machines) để đưa thêm đặc trưng người dùng, sản phẩm, ngữ cảnh',
      ]),
      ('Học phần 4. Học sâu, đồ thị và đa phương thức', '', [
        'Lọc cộng tác bằng mạng nơ-ron (NCF), autoencoder, mô hình hai tháp (two-tower) cho truy xuất ứng viên quy mô lớn',
        'Dự đoán xác suất nhấp: Wide & Deep, DeepFM, DCN; đặc trưng thưa và nhúng',
        'Gợi ý trên đồ thị người dùng – sản phẩm: LightGCN; đồ thị tri thức; đồ thị xã hội và mạng tin cậy',
        'Đa phương thức: dùng ảnh, văn bản, âm thanh của sản phẩm; liên hệ với truy vấn ảnh theo nội dung (Khóa 07)',
        'Kiến trúc hệ thống thực: truy xuất ứng viên bằng chỉ mục vector, xếp hạng, xếp hạng lại theo nhiều mục tiêu',
      ]),
      ('Học phần 5. Gợi ý theo chuỗi, ngữ cảnh và tương tác', '', [
        'Sở thích thay đổi theo thời gian: hàm suy giảm, cửa sổ trượt; mô hình chuỗi GRU4Rec, SASRec, BERT4Rec',
        'Gợi ý theo phiên khi không biết người dùng là ai; gợi ý theo ngữ cảnh và theo địa điểm (POI)',
        'Gợi ý nhiều miền (cross-domain) và chuyển giao tri thức giữa các miền',
        'Cân bằng khai thác và khám phá: multi-armed bandit, contextual bandit; học tăng cường cho lợi ích dài hạn',
        'Mô hình ngôn ngữ lớn cho gợi ý: gợi ý hội thoại, sinh lời giải thích, mô phỏng người dùng; mô hình thế giới (World Model, JEPA) cho dự báo sở thích',
      ]),
      ('Học phần 6. Gợi ý cho nhóm và cho nhiều bên', '', [
        'Gợi ý nhóm: loại nhóm, hình thành nhóm; tổng hợp hồ sơ và tổng hợp kết quả',
        'Chiến lược trung bình, ít khổ nhất (least misery), vui nhất (most pleasure), đa số; Borda Count, TOPSIS',
        'Độ đo mờ, tích phân Choquet và Sugeno: vai trò thành viên, tương tác hỗ trợ và xung đột; khung GEASF của Lab; số mờ trực cảm và neutrosophic',
        'Ảnh hưởng xã hội, thương lượng và đồng thuận; mô phỏng thảo luận nhóm bằng hệ đa tác tử dùng LLM; giải thích gợi ý cho nhóm',
        'Gợi ý hai chiều (việc làm, kết bạn, cố vấn) và gợi ý nhiều bên liên quan: cân bằng lợi ích người dùng, người bán và nền tảng',
      ]),
      ('Học phần 7. Đánh giá và gợi ý có trách nhiệm', '', [
        'Chọn độ đo theo bài toán: MAE, RMSE cho dự đoán điểm; Precision@K, Recall@K, MAP, NDCG@K, HitRate cho xếp hạng; AUC, log loss cho CTR',
        'Cách chia dữ liệu và lỗi thường gặp khi đánh giá ngoại tuyến: rò rỉ theo thời gian, lấy mẫu ứng viên, so sánh không công bằng',
        'Độ phủ, đa dạng, độ mới, bất ngờ thú vị (serendipity); sai lệch do độ phổ biến và vòng lặp phản hồi',
        'Đánh giá nhóm: hài lòng, công bằng, đồng thuận; công bằng cho người dùng và nhà cung cấp; giải thích được',
        'Quyền riêng tư, học liên kết (federated) và quy định bảo vệ dữ liệu cá nhân; đánh giá trực tuyến bằng thử nghiệm A/B',
      ]),
      ('Học phần 8. Thực hành, công cụ và nghiên cứu', '', [
        'Dữ liệu mở: MovieLens, FilmTrust, Amazon Reviews, Yelp, Goodreads, Last.fm, MIND (tin tức), dữ liệu phiên thương mại điện tử',
        'Thư viện: Surprise, implicit, LightFM, RecBole, Microsoft Recommenders; chỉ mục vector FAISS',
        'Dự án mẫu theo từng loại bài toán: gợi ý khóa học cho sinh viên, món tiếp theo trong phiên mua sắm, việc làm hai chiều, điểm du lịch cho nhóm',
        'Seminar: bài báo kinh điển của lĩnh vực và các bài báo của Lab về GEAS, GEASF, gợi ý nhóm bằng tích phân Choquet',
        'Viết đồ án thành bản thảo bài báo: đặt bài toán đúng loại, thực nghiệm tái lập được, so sánh công bằng với phương pháp chuẩn',
      ]),
    ],
    outcome=('Nhận diện và phát biểu đúng loại bài toán gợi ý cho một tình huống thực tế; chọn được dữ liệu, mô hình và độ đo đánh giá phù hợp; '
             'cài đặt và đánh giá được hệ gợi ý cho cá nhân, theo chuỗi và cho nhóm; đọc, tái lập và đề xuất cải tiến cho các phương pháp đã công bố.'),
    note=GHI_CHU_MOI,
  ),
  dict(
    slug='khoa-hoc-ho-tro-quyet-dinh.html', num='09',
    short='Hệ hỗ trợ ra quyết định',
    title='Hệ hỗ trợ ra quyết định: mô hình đa tiêu chí, suy luận trong điều kiện không chắc chắn và AI giải thích được',
    lead='Khóa học trình bày cách xây hệ hỗ trợ ra quyết định từ dữ liệu và tri thức chuyên gia: lý thuyết quyết định, ra quyết định đa tiêu chí (AHP, TOPSIS), hệ luật và suy luận xấp xỉ, cùng các mô hình học máy giải thích được. Ví dụ lấy từ tài chính, y tế và vận hành hệ thống.',
    card='Lý thuyết quyết định, ra quyết định đa tiêu chí, hệ luật và suy luận xấp xỉ, học máy giải thích được, phân tích rủi ro.',
    audience='Học viên cao học, nghiên cứu sinh, giảng viên và chuyên gia phân tích cần mô hình hóa quyết định',
    facts=[('Cấu trúc', '3 học phần'), ('Hình thức', 'Lý thuyết, nghiên cứu tình huống, thực hành Python'),
           ('Đánh giá', 'Đồ án hệ hỗ trợ quyết định cho một bài toán thật'), ('Học trước', 'Khóa 01')],
    why=[('Mô hình quyết định', 'Cây quyết định, giá trị kỳ vọng, hàm hữu dụng; ra quyết định đa tiêu chí AHP, TOPSIS.'),
         ('Suy luận', 'Hệ luật chuyên gia, suy luận mờ và suy luận ngôn ngữ, kết hợp tri thức với dữ liệu.'),
         ('Tin cậy', 'Giải thích quyết định, phân tích độ nhạy, kiểm soát rủi ro khi dùng AI.')],
    modules=[
      ('Học phần 1. Cơ sở ra quyết định', '', [
        'Quyết định trong điều kiện chắc chắn, rủi ro và không chắc chắn',
        'Cây quyết định, giá trị kỳ vọng, hàm hữu dụng',
        'Ra quyết định đa tiêu chí: xác định trọng số, AHP, TOPSIS, phân tích độ nhạy',
      ]),
      ('Học phần 2. Tri thức và suy luận', '', [
        'Hệ luật chuyên gia và cách thu nhận tri thức',
        'Suy luận xấp xỉ với logic mờ và đại số gia tử',
        'Kết hợp tri thức chuyên gia với mô hình học từ dữ liệu',
      ]),
      ('Học phần 3. Hệ thống và ứng dụng', '', [
        'Kiến trúc hệ hỗ trợ quyết định: dữ liệu, mô hình, giao diện',
        'Mô hình học máy giải thích được: cây quyết định, SHAP',
        'Ứng dụng: phân loại rủi ro tài chính, hỗ trợ chẩn đoán, điều khiển an toàn thông tin thích nghi',
      ]),
    ],
    outcome='Mô hình hóa được một bài toán quyết định, chọn và kết hợp đúng phương pháp, xây được bản thử nghiệm có giải thích và phân tích độ nhạy.',
    note=GHI_CHU_MOI,
  ),
  dict(
    slug='khoa-hoc-logic-mo.html', num='10',
    short='Logic mờ và các mở rộng: số mờ trực cảm, neutrosophic, picture fuzzy',
    title='Logic mờ và các mở rộng: tập mờ, số mờ trực cảm, tập neutrosophic và tập mờ bức tranh',
    lead='Khóa học đi từ tập mờ, logic mờ và các hệ suy luận Mamdani, Sugeno, loại hai, ANFIS đến các mở rộng mô tả thêm độ không thuộc và độ do dự: tập mờ và số mờ trực cảm (intuitionistic fuzzy), tập neutrosophic (đúng, không xác định, sai) và tập mờ bức tranh (picture fuzzy). Học viên học phép toán, độ đo khoảng cách và tương tự, toán tử tổng hợp, rồi áp dụng vào ra quyết định nhóm, phân cụm và phát hiện cộng đồng.',
    card='Tập mờ, Mamdani, Sugeno, loại hai, ANFIS; số mờ trực cảm, neutrosophic, picture fuzzy; độ đo và toán tử tổng hợp.',
    audience='Học viên cao học, nghiên cứu sinh và giảng viên quan tâm tính toán mềm và mô hình hóa thông tin không chắc chắn',
    facts=[('Cấu trúc', '3 học phần'), ('Hình thức', 'Lý thuyết, seminar đọc bài báo, thực hành Python'),
           ('Đánh giá', 'Bài tập lớn cài đặt và so sánh các mở rộng trên một bài toán ra quyết định'), ('Học trước', 'Khóa 01')],
    why=[('Logic mờ', 'Tập mờ, phép toán, quan hệ mờ; hệ suy luận Mamdani, Sugeno, loại hai và ANFIS.'),
         ('Các mở rộng của tập mờ', 'Độ không thuộc và độ do dự; ba thành phần của neutrosophic; bốn thành phần của tập mờ bức tranh.'),
         ('Tính toán và ứng dụng', 'Khoảng cách, tương tự, entropy, toán tử tổng hợp; ra quyết định, phân cụm, phát hiện cộng đồng.')],
    modules=[
      ('Học phần 1. Tập mờ và logic mờ', '', [
        'Tập mờ, hàm thuộc; t-chuẩn và t-đối chuẩn',
        'Quan hệ mờ và luật mờ; hệ suy luận Mamdani và Sugeno',
        'Logic mờ loại hai; mạng nơ-ron mờ ANFIS',
      ]),
      ('Học phần 2. Tập mờ trực cảm và số mờ trực cảm', '', [
        'Hàm thuộc, hàm không thuộc và độ do dự',
        'Số mờ trực cảm tam giác, hình thang và Gauss; phép toán, hàm điểm, so sánh',
        'Độ đo khoảng cách, độ tương tự và entropy trên tập mờ trực cảm',
      ]),
      ('Học phần 3. Tập neutrosophic và tập mờ bức tranh', '', [
        'Tập neutrosophic: ba thành phần đúng, không xác định, sai',
        'Tập mờ bức tranh: tán thành, trung lập, phản đối và từ chối',
        'Toán tử tổng hợp: trung bình có trọng số, Einstein, Hamacher',
        'Ứng dụng: ra quyết định đa tiêu chí và ra quyết định nhóm, phân cụm, phát hiện cộng đồng',
      ]),
    ],
    outcome='Chọn được loại tập mờ phù hợp với dạng thông tin không chắc chắn của bài toán; cài đặt phép toán, độ đo, toán tử tổng hợp và so sánh được kết quả giữa các mở rộng.',
    note=GHI_CHU_MOI,
  ),
  dict(
    slug='khoa-hoc-dai-so-gia-tu.html', num='11',
    short='Đại số gia tử: ngữ nghĩa, luật và tính toán',
    title='Đại số gia tử (Hedge Algebra): ngữ nghĩa định lượng, hệ luật ngôn ngữ và tính toán',
    lead='Khóa học trình bày đại số gia tử như một cách tiếp cận đại số cho biến ngôn ngữ: cấu trúc thứ tự của các hạng từ, độ đo tính mờ và ánh xạ định lượng ngữ nghĩa; xây dựng hệ luật ngôn ngữ và suy luận nội suy; tính toán trên dữ liệu thật và so sánh với các hệ mờ chuẩn. Ứng dụng gồm tăng cường độ tương phản ảnh, phân loại rủi ro tài chính và điều khiển thích nghi.',
    card='Biến ngôn ngữ, gia tử, độ đo tính mờ, định lượng ngữ nghĩa; hệ luật ngôn ngữ, suy luận nội suy; tính toán và ứng dụng.',
    audience='Học viên cao học, nghiên cứu sinh và giảng viên quan tâm mô hình hóa tri thức ngôn ngữ và tính toán mềm',
    facts=[('Cấu trúc', '3 học phần: ngữ nghĩa, luật, tính toán'), ('Hình thức', 'Lý thuyết, seminar đọc bài báo, thực hành Python'),
           ('Đánh giá', 'Bài tập lớn so sánh hệ đại số gia tử với hệ mờ chuẩn trên cùng một bài toán'), ('Học trước', 'Khóa 01; nên học Khóa 10')],
    why=[('Ngữ nghĩa', 'Thứ tự của các hạng từ, tính kế thừa ngữ nghĩa, độ đo tính mờ, giá trị định lượng ngữ nghĩa.'),
         ('Luật', 'Hệ luật ngôn ngữ nhiều tiền đề, gộp tiền đề, suy luận nội suy, tính đơn điệu của hệ luật.'),
         ('Tính toán', 'Tối ưu tham số từ dữ liệu, cài đặt, so sánh với các hệ mờ chuẩn trên cùng dữ liệu.')],
    modules=[
      ('Học phần 1. Ngữ nghĩa', '', [
        'Biến ngôn ngữ và cấu trúc thứ tự; phần tử sinh, gia tử dương và gia tử âm',
        'Tính kế thừa ngữ nghĩa; độ đo tính mờ của hạng từ và của gia tử',
        'Ánh xạ định lượng ngữ nghĩa và khoảng tính mờ',
      ]),
      ('Học phần 2. Luật', '', [
        'Hệ luật ngôn ngữ dạng Nếu – Thì nhiều tiền đề; gộp tiền đề bằng giá trị ngữ nghĩa',
        'Đường cong và siêu mặt ngữ nghĩa; suy luận nội suy',
        'Bảng dấu và tính đơn điệu của hệ luật',
      ]),
      ('Học phần 3. Tính toán', '', [
        'Tối ưu tham số đại số gia tử từ dữ liệu; cài đặt Python',
        'So sánh với Mamdani, logic mờ loại hai và ANFIS trên cùng dữ liệu, cùng cách đánh giá',
        'Ứng dụng: tăng cường độ tương phản ảnh, phân loại rủi ro tài chính, chính sách an toàn thông tin thích nghi',
      ]),
    ],
    outcome='Xây dựng được hệ luật ngôn ngữ dựa trên đại số gia tử, tính toán và kiểm chứng trên dữ liệu thật; viết được phần phương pháp của một bài báo về đại số gia tử.',
    note=GHI_CHU_MOI,
  ),
]
COURSES.append(dict(
    slug='khoa-hoc-do-do.html', num='12',
    short='Độ đo tương tự và độ đo khoảng cách',
    title='Độ đo tương tự và độ đo khoảng cách',
    lead='Gần như mọi bài toán tìm kiếm, phân cụm, gợi ý và phân lớp đều dựa trên một độ đo "giống nhau" hay "cách xa nhau". Khóa học hệ thống hóa các độ đo: tiên đề của metric, họ Minkowski, cosine, tương quan, Mahalanobis; độ đo trên tập hợp, chuỗi, phân phối và đồ thị; độ đo trên tập mờ và tập mờ trực cảm; học độ đo từ dữ liệu. Mỗi độ đo đi kèm điều kiện dùng đúng và ảnh hưởng của chuẩn hóa dữ liệu.',
    card='Tiên đề metric, Minkowski, cosine, Mahalanobis; Jaccard, edit distance, KL, Wasserstein; độ đo trên tập mờ; học độ đo.',
    audience='Học viên cao học, nghiên cứu sinh, giảng viên và kỹ sư nghiên cứu cần chọn và chứng minh tính chất của độ đo',
    facts=[('Cấu trúc', '3 học phần'), ('Hình thức', 'Lý thuyết, chứng minh, thực hành Python'),
           ('Đánh giá', 'Bài tập lớn so sánh các độ đo trên một bài toán truy vấn hoặc phân cụm'), ('Học trước', 'Khóa 01')],
    why=[('Nền tảng', 'Tiên đề metric, giả metric, độ tương tự và cách chuyển đổi giữa hai loại; tính chất cần chứng minh khi đề xuất độ đo mới.'),
         ('Họ độ đo', 'Vector, tập hợp, chuỗi, phân phối xác suất, đồ thị, tập mờ và tập mờ trực cảm.'),
         ('Chọn và học độ đo', 'Ảnh hưởng của chuẩn hóa, tỉ lệ, chiều cao; học độ đo Mahalanobis, NCA, học theo bộ ba.')],
    modules=[
      ('Học phần 1. Độ đo trên không gian vector', '', [
        'Tiên đề metric, giả metric, siêu metric; độ tương tự và quan hệ với khoảng cách',
        'Họ Minkowski (L1, L2, L∞), cosine, tương quan Pearson, Mahalanobis',
        'Chuẩn hóa, tỉ lệ và hiện tượng tập trung khoảng cách khi số chiều lớn',
      ]),
      ('Học phần 2. Độ đo trên tập hợp, chuỗi, phân phối và đồ thị', '', [
        'Jaccard, Dice, Tversky; khoảng cách Hamming, Levenshtein (edit distance)',
        'Độ đo giữa phân phối: KL, Jensen–Shannon, Hellinger, Wasserstein',
        'Khoảng cách trắc địa và khoảng cách trên đồ thị; liên hệ với xếp hạng đa tạp',
      ]),
      ('Học phần 3. Độ đo trên tập mờ và học độ đo', '', [
        'Độ đo khoảng cách, tương tự và entropy trên tập mờ, tập mờ trực cảm, neutrosophic',
        'Học độ đo từ dữ liệu: Mahalanobis, NCA, học theo bộ ba; kết hợp nhiều độ đo',
        'Ứng dụng và đánh giá: truy vấn ảnh, hệ gợi ý, phân cụm; kiểm định sự khác biệt giữa các độ đo',
      ]),
    ],
    outcome='Chọn được độ đo phù hợp với dữ liệu và bài toán, chứng minh được các tính chất cần có khi đề xuất độ đo mới, và đánh giá được ảnh hưởng của độ đo tới kết quả.',
    note=GHI_CHU_MOI,
))
GROUP_OF['12'] = 'hoc-thuat'
for _c in COURSES:
    _c['group'] = GROUP_OF[_c['num']]
_thu_tu = {g: i for i, (g, _, _) in enumerate(GROUPS)}
THU_TU_KHOA = ['01', '10', '11', '12', '03', '07', '08', '09', '02', '05', '06', '04']
# Nhóm học thuật chia hai phần: công cụ nền tảng và định hướng chủ đề
SUBGROUPS = [('cong-cu', 'Công cụ nền tảng'), ('chu-de', 'Định hướng chủ đề nghiên cứu')]
SUB_OF = {'01': 'cong-cu', '10': 'cong-cu', '11': 'cong-cu', '12': 'cong-cu', '03': 'cong-cu', '07': 'chu-de', '08': 'chu-de', '09': 'chu-de'}
COURSES.sort(key=lambda c: (_thu_tu[c['group']], THU_TU_KHOA.index(c['num'])))
for _c in COURSES:
    if _c['num'] == '01':
        _c['short'] = 'Ngôn ngữ Toán học cho nghiên cứu học thuật'
        _c['title'] = 'Ngôn ngữ Toán học cho nghiên cứu học thuật: từ Giải tích, Đại số tuyến tính đến Toán tài chính'
    if _c['num'] == '03':
        _c['short'] = 'Học máy, Học sâu và LLMs'
        _c['title'] = 'Học máy, Học sâu và các mô hình ngôn ngữ lớn (LLMs): kiến thức và kỹ năng nền tảng'
    _c['sub'] = SUB_OF.get(_c['num'], '')
    if _c['num'] == '08':
        _c['short'] = 'Hệ gợi ý và gợi ý nhóm'
        _c['title'] = 'Hệ gợi ý và gợi ý nhóm: các loại bài toán, mô hình, đánh giá và gợi ý cho nhiều người'
