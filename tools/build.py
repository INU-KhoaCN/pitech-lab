"""Sinh toàn bộ trang HTML tĩnh của Pitech Lab.
Chạy:  python3 tools/build.py   (từ thư mục gốc của repo)
Sửa nội dung trong tools/*.py rồi chạy lại; không sửa tay các tệp .html được sinh ra."""
import os
import sys
from html import escape as e

sys.path.insert(0, os.path.dirname(__file__))
from layout import (page, redirect, page_hero, section, head, chips, rows, steps, cards, cta, facts,
                    LAB_MAIL, LAB_PHONE, LAB_PHONE_TEL, LAB_ADDR, ICON)
from courses import COURSES, TRACK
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
             ('An toàn cho hệ đa tác tử', 'Agent kế thừa đúng quyền của người dùng (RBAC/ABAC), chỉ đọc dữ liệu nghiệp vụ, chạy mã trong sandbox, che dữ liệu cá nhân và ghi vết mọi bước.'),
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
    ('2026', 'cong-bo', 'Công bố', 'Consensus-Driven Group Recommendation on Sparse Explicit Feedback: A Collaborative Filtering and Choquet–Borda Aggregation Framework', 'Bản thảo arXiv:2603.21012 [cs.IR]. Nguyễn Văn Anh, Ngô Hoàng Huy, Ngô Nguyên Khôi, Phạm Thị Ngọc, Ngô Mai Bảo Khánh, Nguyễn Văn Quyến.'),
    ('2026', 'cong-bo', 'Công bố', 'Jaccard-Integrated Collaborative Filtering for Group Recommender Systems Based on the Choquet Fuzzy Integral', 'Hội thảo quốc gia VNICT 2026, Trường Đại học Hà Nội. Phạm Thị Ngọc và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'Efficient Open-Vocabulary Visual Relationship Detection via Semantic Filtering and Greedy Matching', 'Discover Artificial Intelligence (Scopus Q1). Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'Applying DevSecOps for Secure Software Deployment in Cloud Computing Environments', 'Hội nghị SCI-2026, giải Best Paper Award. Phạm Thị Ngọc, Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'A RabbitMQ-Driven Microservice Architecture Integrated with Generative AI for Educational Question Bank Management', 'Hội nghị ICMEET-2026, giải Best Paper Award. Trần Trung và cộng sự.'),
    ('2026', 'cong-bo', 'Công bố', 'U-Norm: A Geometry-Preserving Framework for Global Affine Vector Normalization with Applications to Image Retrieval', 'Bản thảo trên ResearchGate. Nguyễn Thanh Ý, Ngô Nguyên Khôi, Phạm Thị Ngọc, Ngô Hoàng Huy, Ngô Mai Bảo Khánh.'),
    ('2026', 'cong-bo', 'Công bố', 'Learning Linear Fusion Weights for Pretrained CNN/Transformer Features in Content-Based Image Retrieval', 'Bản thảo trên ResearchGate.'),
    ('2025', 'cong-bo', 'Công bố', 'A Novel Fusion Ranking Multi-Query Method for Image Retrieval and its Application in Skin Disease Diagnosis', 'Nonlinear Phenomena in Complex Systems 28(4), 367–376 (Scopus). Trần Văn Huy, Đào Văn Tuyết, Ngô Nguyên Khôi, S. Ablameyko, Ngô Hoàng Huy, Nguyễn Văn Đoàn.'),
    ('2025', 'cong-bo', 'Công bố', 'Investigating Security Challenges and Implementing Secure Features in Mobile App Development with React Native and Kotlin', 'IEEE EEE-AM 2025 (Scopus). Phạm Thị Ngọc và cộng sự.'),
    ('2025', 'de-tai', 'Đề tài', 'Ứng dụng AI và Big Data trong đánh giá thể chất sinh viên các trường đại học sư phạm', 'Quỹ Phát triển khoa học và công nghệ Quốc gia (NAFOSTED), mã NCUD.10-2025.08, từ 2025. Các thành viên Lab tham gia nghiên cứu; sản phẩm PoseAI phát triển từ đề tài này.'),
    ('2024–2025', 'de-tai', 'Đề tài', 'Nghiên cứu, ứng dụng công nghệ Big Data xây dựng hệ thống quản lý dữ liệu', 'Đề tài cấp Bộ, 12/2024 – 12/2025. Các thành viên Lab tham gia nghiên cứu.'),
    ('2024–2025', 'dao-tao', 'Đào tạo', 'Hai nghiên cứu sinh bảo vệ thành công luận án tiến sĩ', 'Do TS. Ngô Hoàng Huy hướng dẫn chính, tại Trường Đại học Điện lực, về truy vấn ảnh theo nội dung và xếp hạng đa tạp.'),
    ('2024', 'cong-bo', 'Công bố', 'Nonlinear Fusion of Multiple Efficient Manifold Rankings in Content-Based Medical Image Retrieval', 'International Symposium on Grids & Clouds (ISGC 2024), Đài Bắc. Proceedings of Science 458.'),
    ('2024', 'cong-bo', 'Công bố', 'Combining EMR Rankings for Multi-Image Queries', 'International Computer Symposium (ICS 2024), Đài Loan.'),
    ('2024', 'cong-bo', 'Công bố', 'Ba báo cáo tại Hội nghị FAIR 2024', 'Học chuẩn hóa đặc trưng ảnh bằng cực đại chuẩn Frobenius; xác định đường F0 của đoạn hữu thanh trong câu tiếng Việt; nhận dạng sản phẩm bằng học sâu kết hợp tri thức ngữ nghĩa.'),
]


def activity_list(items, list_id=None, show_type=True):
    lis = []
    for year, typ, label, title, body in items:
        t = f'<span class="type">{label}</span>' if show_type else ''
        lis.append(f'<li data-type="{typ}"><time>{year}</time><div>{t}<h3>{e(title)}</h3><p>{e(body)}</p></div></li>')
    i = f' id="{list_id}"' if list_id else ''
    return f'<ol class="timeline"{i}>' + ''.join(lis) + '</ol>'


def course_cards(limit=None):
    out_ = []
    for c in COURSES[:limit]:
        out_.append(f'<a class="card card-link course-card" href="{c["slug"]}"><span class="num">Khóa {c["num"]}</span>'
                    f'<h3>{e(c["short"])}</h3><p class="desc">{e(c["card"])}</p>'
                    f'<p class="for">Dành cho: {e(c["audience"])}</p></a>')
    return '<div class="grid g3">' + ''.join(out_) + '</div>'


def track_html():
    return '<ol class="track">' + ''.join(f'<li><b>{e(b)} · Khóa {e(n)}</b><span>{e(s)}</span></li>' for n, b, s in TRACK) + '</ol>'


# ---------------------------------------------------------------- Trang chủ
def build_index():
    hero = f'''<section class="hero"><div class="wrap hero-grid">
<div>
  <h1>Nghiên cứu AI, làm sản phẩm và đào tạo kỹ sư từ bài toán thật<span class="dot-accent">.</span></h1>
  <p class="lead">Pitech Lab thuộc Innotech Solutions. Chúng tôi phát triển phương pháp mới về tìm kiếm ảnh, hệ gợi ý và hệ đa tác tử, đưa kết quả vào sản phẩm, và dạy lại chính những gì mình làm.</p>
  <div class="actions"><a class="btn btn-primary" href="khoa-hoc.html">Xem các khóa học{ARROW}</a><a class="btn btn-ghost" href="nghien-cuu.html">Hướng nghiên cứu</a></div>
  <ul class="hero-facts">
    <li><strong>3</strong> hướng nghiên cứu</li><li><strong>3</strong> sản phẩm</li><li><strong>6</strong> khóa học</li><li><strong>2</strong> đề tài cấp quốc gia và cấp Bộ đang tham gia</li>
  </ul>
</div>
<figure class="hero-art"><img src="assets/img/hero-knot.webp" width="900" height="900" alt="Hình khối 3D nút ba lá bằng thủy tinh xanh ngọc, có rãnh chạy dọc thân" fetchpriority="high"></figure>
</div></section>'''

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
      <li><div><h3><a href="webdoc.html">WebDoc Genadata</a></h3></div><div><p>Quản lý, tìm kiếm và khai thác tài liệu có AI Agent, trong đúng phạm vi quyền của từng người.</p></div></li>
      <li><div><h3><a href="poseai.html">PoseAI</a></h3></div><div><p>Phân tích tư thế vận động của sinh viên bằng camera, cảm biến và 7 agent; giảng viên duyệt kết quả trước khi chốt điểm.</p></div></li>
      <li><div><h3><a href="face-recognition.html">Điểm danh bằng khuôn mặt</a></h3></div><div><p>Nhận diện khuôn mặt bằng embedding, tìm kiếm nhanh với FAISS, có nhật ký và báo cáo.</p></div></li>
    </ul>
    <p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="san-pham.html">Tất cả sản phẩm</a></p>
  </div>
</div>''', mist=True)

    courses = section(head('Khóa học', 'Sáu khóa đi từ nền tảng toán và dữ liệu đến tác nhân AI, cộng một khóa cho người đi làm không cần lập trình.') +
                      track_html() + '<div style="height:32px"></div>' + course_cards() +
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

    body = hero + research + products + courses + team + recent + cta(
        'Có bài toán cần nghiên cứu hoặc cần đội làm sản phẩm AI?',
        'Gửi mô tả ngắn, Lab sẽ phản hồi để trao đổi phạm vi và cách thử nghiệm đầu tiên.')
    out('index.html', page('index.html', 'Pitech Lab', 'Pitech Lab (Innotech Solutions): nghiên cứu trí tuệ nhân tạo, sản phẩm WebDoc Genadata và PoseAI, khóa học Toán cho AI, phân tích dữ liệu, học máy, LLM và Agentic AI.',
                           'home', body, full_title='Pitech Lab | Nghiên cứu AI, sản phẩm và đào tạo kỹ sư AI'))


# ---------------------------------------------------------------- Nghiên cứu
def build_research():
    blocks = []
    for d in DIRECTIONS:
        topics = ''.join(f'<li><h3>{e(t)}</h3><p>{e(b)}</p></li>' for t, b in d['topics'])
        blocks.append(f'<article class="direction" id="{d["id"]}"><div><span class="dir-label">{d["label"]}</span><h2>{e(d["name"])}</h2>'
                      f'<p>{e(d["intro"])}</p><p class="muted">{e(d["focus"])}</p>{chips(d["tags"])}</div>'
                      f'<ul class="topic-list">{topics}</ul></article>')
    body = page_hero('Hoạt động nghiên cứu khoa học',
                     'Pitech Lab nghiên cứu phương pháp mới, chứng minh cơ sở toán học, đánh giá thực nghiệm và đưa kết quả vào sản phẩm cho y tế, công nghiệp, nông nghiệp, kinh tế, kinh doanh và tài chính.',
                     [('index.html', 'Trang chủ'), (None, 'Nghiên cứu')])
    body += section(''.join(blocks))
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
<p>Nền tảng quản lý, tìm kiếm và khai thác tài liệu đa định dạng tích hợp AI Agent: một kho chung cho mọi phòng ban, tìm bằng câu hỏi tiếng Việt hoặc theo metadata, trả lời kèm nguồn trong đúng phạm vi quyền của từng người.</p>
{chips(['AI Agent', 'RAG', 'OCR tiếng Việt', 'RBAC/ABAC', 'API'])}<p style="margin-top:20px"><a class="btn btn-ghost btn-sm" href="webdoc.html">Xem chi tiết</a></p></div>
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


def build_webdoc():
    body = page_hero('WebDoc Genadata: quản lý, tìm kiếm và khai thác tài liệu tích hợp AI Agent',
                     'Một kho tài liệu chung cho mọi phòng ban, tìm bằng câu hỏi tiếng Việt hoặc theo metadata chuyên sâu, có trợ lý AI hỗ trợ trong đúng phạm vi quyền của từng người. Dùng cho hành chính công, giáo dục và doanh nghiệp.',
                     [('index.html', 'Trang chủ'), ('san-pham.html', 'Sản phẩm'), (None, 'WebDoc Genadata')],
                     '<div class="actions"><a class="btn btn-primary" href="contact.html">Đặt lịch demo</a><a class="btn btn-ghost" href="https://genadata.com" target="_blank" rel="noopener">Trang Genadata</a></div>')
    body += section(head('Bài toán', 'Tài liệu nhiều nhưng khó tìm, khó dùng.') + cards([
        ('', 'Hồ sơ nằm rải rác', 'Mỗi phòng ban lưu một kiểu, chia sẻ qua thư mục chung, email, tin nhắn nên khó thu hồi và khó truy vết.', None, None),
        ('', 'Không tìm được theo nội dung', 'Văn bản scan, ảnh chụp chỉ tìm được theo tên tệp, phải mở từng bản để đọc.', None, None),
        ('', 'Báo cáo vẫn tổng hợp thủ công', 'Dữ liệu khách hàng, kế toán nằm ở các hệ thống riêng, lãnh đạo phải chờ tổng hợp.', None, None),
    ]))
    body += section(f'''<div class="split split--media"><div>{head('Hỏi bằng tiếng Việt, trả lời kèm tài liệu gốc')}
<ul class="rows"><li><div><h3>Một kho tập trung</h3></div><div><p>Danh mục, phiên bản, lịch sử thay đổi, thùng rác khôi phục.</p></div></li>
<li><div><h3>Tìm nhanh, tìm đúng</h3></div><div><p>Theo metadata, toàn văn (kể cả bản scan đã OCR), biểu thức AND / OR / NOT và theo ngữ nghĩa câu hỏi.</p></div></li>
<li><div><h3>Đúng người, đúng quyền</h3></div><div><p>Phân quyền theo vai trò (RBAC) và theo phạm vi dữ liệu, đơn vị (ABAC); cấp hoặc thu hồi quyền dùng từng chức năng AI.</p></div></li>
<li><div><h3>AI hỗ trợ công việc</h3></div><div><p>Phân loại, tóm tắt, hỏi đáp có trích dẫn, nhắc việc, tổng hợp số liệu. Người có thẩm quyền vẫn là người quyết định.</p></div></li></ul></div>
<figure class="figure"><img src="assets/img/webdoc-hoi-dap.webp" width="1600" height="770" loading="lazy" alt="Người dùng hỏi về quy định đào tạo tiến sĩ, WebDoc Genadata trả về hai tài liệu với trích đoạn nội dung liên quan."><figcaption>Hỏi đáp trên kho tài liệu. Thông tin cá nhân trong ảnh đã được che.</figcaption></figure></div>''', mist=True)
    body += section(head('Năm nhóm chức năng') + cards([
        ('Quản trị', 'Quản trị hệ thống', 'Người dùng, nhóm, tổ chức, phòng ban; nhật ký hoạt động; sao lưu và khôi phục; theo dõi dung lượng; giao diện, logo theo tổ chức.', None, None),
        ('Thu thập', 'Thu thập và lưu trữ', 'Tải văn bản, hình ảnh, PDF; kết nối cơ sở dữ liệu SQL, NoSQL và API; lọc trùng, đánh dấu dữ liệu mâu thuẫn; OCR tiếng Việt và tiếng Anh tự phát triển.', None, None),
        ('Tìm kiếm', 'Tìm kiếm thông minh', 'Từ khóa, cụm từ, biểu thức logic; theo cơ quan ban hành, mã hiệu, ngày phát hành, nhãn; gợi ý theo lịch sử; kết quả kèm trích đoạn.', None, None),
        ('Khai thác', 'Khai thác và phân tích', 'Chia sẻ theo người, nhóm, tổ chức; thống kê theo loại, metadata, lượt truy cập; báo cáo định kỳ; API tìm kiếm và phân tích.', None, None),
        ('Bảo mật', 'Bảo mật và tuân thủ', 'Mã hóa dữ liệu lưu trữ, phân quyền chi tiết theo vai trò và tổ chức, cảnh báo truy cập trái phép và thao tác bất thường.', None, None),
        ('GENAlytic', 'Tạo nội dung từ tài liệu', 'Ghi chú AI, tóm tắt, podcast ngắn và slide tóm tắt, tự ghi số hiệu và ngày ban hành của văn bản được dùng.', None, None),
    ]))
    body += section(head('Mọi yêu cầu AI đều đi qua kiểm soát quyền', 'Một lớp điều phối dùng chung cho mọi trợ lý. Mô hình chạy nội bộ hoặc gọi qua API có kiểm soát; lịch sử yêu cầu và kết quả được lưu để kiểm tra lại.') +
                    '<div class="narrow">' + steps([
                        ('Yêu cầu', 'Câu hỏi hoặc thao tác của người dùng.'),
                        ('Kiểm tra quyền', 'RBAC, ABAC và quyền dùng từng chức năng AI.'),
                        ('Định tuyến', 'Chọn công cụ phù hợp trong danh mục quản trị viên đã duyệt.'),
                        ('Kết quả', 'Trả lời kèm nguồn tham chiếu và ghi vào nhật ký.'),
                    ]) + '</div>', mist=True, id='tro-ly')
    body += section(head('Bốn trợ lý cho công việc hằng ngày') + cards([
        ('Văn thư, cán bộ', 'Trợ lý hồ sơ, tài liệu', 'Gợi ý phân loại, tóm tắt nội dung chính và các trường cơ bản như số, ngày văn bản để người dùng kiểm tra.', None, None),
        ('Tất cả người dùng', 'Hỏi đáp trên kho tài liệu', 'Hỏi bằng tiếng Việt trên tài liệu được phép xem, trả lời kèm tài liệu gốc, lưu lịch sử hỏi đáp.', None, None),
        ('Lãnh đạo, cán bộ', 'Trợ lý theo dõi công việc', 'Tổng hợp hồ sơ quá hạn, thiếu thông tin; gợi ý bước xử lý tiếp theo; nhắc việc định kỳ.', None, None),
        ('Lãnh đạo, cán bộ', 'Trợ lý số liệu, báo cáo', 'Hỏi đáp trên dữ liệu nghiệp vụ đã kết nối (chỉ đọc), hiển thị bảng, biểu đồ, gợi ý dự thảo báo cáo.', None, None),
    ], cols=2))
    body += section(head('Dữ liệu của đơn vị ở lại trong đơn vị') + rows([
        ('Triển khai tại chỗ', '<p>Vận hành trên máy chủ của đơn vị hoặc đám mây tương đương.</p>'),
        ('AI không vượt quyền', '<p>Agent kế thừa đúng quyền người dùng, xác thực JWT; mã do AI sinh để phân tích số liệu chạy trong sandbox.</p>'),
        ('Che dữ liệu nhạy cảm', '<p>Ẩn các trường thông tin khách hàng theo cấu hình.</p>'),
        ('Nhật ký và sao lưu', '<p>Ghi lại thao tác và việc sử dụng AI; sao lưu định kỳ và khôi phục khi cần.</p>'),
    ]) + '<h3 style="margin:36px 0 8px">Công nghệ</h3>' + chips(['ReactJS', 'Java Spring Boot', 'Python', 'PostgreSQL', 'MongoDB', 'Elasticsearch', 'Kafka', 'Vector embedding', 'RAG', 'Docker']), mist=True)
    body += section(head('Lộ trình triển khai') + '<div class="narrow">' + steps([
        ('Khảo sát', 'Quy trình, loại hồ sơ, nguồn dữ liệu.'), ('Tùy biến', 'Cấu hình và lập trình theo nghiệp vụ.'),
        ('Kiểm thử', 'Chức năng, phân quyền, AI.'), ('Cài đặt', 'Đóng gói container, máy chủ tại chỗ.'), ('Hướng dẫn', 'Người dùng và quản trị viên.'),
    ]) + '</div>')
    body += cta('Bắt đầu từ một buổi demo', 'Lab demo trên bộ tài liệu mẫu của đơn vị, rồi khảo sát để chốt phạm vi chức năng, nguồn dữ liệu và hạ tầng.', label='Đặt lịch demo')
    out('webdoc.html', page('webdoc.html', 'WebDoc Genadata', 'WebDoc Genadata: nền tảng quản lý, tìm kiếm và khai thác tài liệu tích hợp AI Agent của Pitech Lab.', 'products', body))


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
    rows_ = ''.join(f'<li><div><span class="kicker">Khóa {c["num"]}</span><h3><a href="{c["slug"]}">{e(c["short"])}</a></h3></div>'
                    f'<div><p>{e(c["card"])}</p><p class="meta muted small" style="margin-top:6px">Dành cho: {e(c["audience"])}</p></div></li>' for c in COURSES)
    body = page_hero('Khóa học tại Pitech Lab',
                     'Sáu khóa học được xây từ đề cương đại học và từ chính các dự án của Lab. Năm khóa nối thành một lộ trình từ toán và dữ liệu đến tác nhân AI; một khóa dành riêng cho người đi làm không cần lập trình.',
                     [('index.html', 'Trang chủ'), (None, 'Khóa học')],
                     '<div class="actions"><a class="btn btn-primary" href="contact.html?khoa=Tư vấn lộ trình">Tư vấn lộ trình</a></div>')
    body += section(head('Lộ trình gợi ý cho người muốn làm AI', 'Học theo thứ tự dưới đây. Người đã có nền tảng có thể bắt đầu từ khóa phù hợp sau buổi trao đổi với Lab.') + track_html() +
                    '<p class="muted small" style="margin-top:22px">Khóa 04 (AI thực chiến cho người đi làm) học độc lập, không cần các khóa khác.</p>')
    body += section(head('Sáu khóa học') + course_cards(), mist=True)
    body += section(head('Tóm tắt nội dung') + f'<ul class="rows">{rows_}</ul>')
    body += cta('Muốn đăng ký hoặc mở lớp cho đơn vị?', 'Lab tổ chức lớp mở và lớp riêng theo yêu cầu của trường, doanh nghiệp.', href='contact.html?khoa=Mở lớp cho đơn vị', label='Gửi yêu cầu')
    out('khoa-hoc.html', page('khoa-hoc.html', 'Khóa học', 'Sáu khóa học của Pitech Lab: Toán cho AI, Phân tích dữ liệu chuyên sâu, Học máy – Học sâu – LLM, AI thực chiến, Kỹ sư AI và Agentic AI.', 'courses', body))

    for i, c in enumerate(COURSES):
        q = f'contact.html?khoa={c["short"]}'
        body = page_hero(c['title'], e(c['lead']), [('index.html', 'Trang chủ'), ('khoa-hoc.html', 'Khóa học'), (None, f'Khóa {c["num"]}')],
                         f'<div class="actions"><a class="btn btn-primary" href="{q}">Đăng ký khóa học</a><a class="btn btn-ghost" href="#noi-dung">Xem nội dung</a></div>')
        body += section(facts([('Dành cho', c['audience'])] + c['facts']), tight=True)
        if c.get('why') and c['slug'] == 'khoa-hoc-toan.html':
            body += section(head('Toán dùng ở đâu trong AI', 'Mỗi phần toán trong khóa được gắn với chỗ nó xuất hiện trong mô hình thật.') +
                            rows([(t, f'<p>{e(b)}</p>') for t, b in c['why']]), mist=True)
        elif c.get('why'):
            body += section(head('Ba mảng kỹ năng') + cards([('', t, e(b), None, None) for t, b in c['why']]), mist=True)
        mods = ''.join(f'<div class="module"><div><h3>{e(t)}</h3>' + (f'<p class="src">{e(src)}</p>' if src else '') + '</div><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul></div>'
                       for t, src, items in c['modules'])
        body += section(head('Nội dung chi tiết') + mods, id='noi-dung')
        if c.get('projects'):
            body += section(head('Bài tập lớn') + cards([('', t, e(b), None, None) for t, b in c['projects']], cols=2), mist=True)
        if c.get('principles'):
            body += section(head('Nguyên tắc xuyên suốt') + '<ul class="rows">' + ''.join(f'<li><div><h3>{e(p)}</h3></div><div></div></li>' for p in c['principles']) + '</ul>', tight=True)
        if c.get('competencies'):
            body += section(head('Bốn nhóm năng lực đầu ra', 'Theo bản đồ kỹ năng AI Engineering của Andrew Ng và DeepLearning.AI. Mỗi bài tập phải để lại bằng chứng cho từng nhóm.') +
                            cards([('', t, e(b), None, None) for t, b in c['competencies']], cols=2), mist=True)
        extra = f'<div class="note" style="margin-top:20px"><p>{e(c["note"])}</p></div>' if c.get('note') else ''
        nxt = COURSES[(i + 1) % len(COURSES)]
        body += section(f'<div class="split split--even"><div>{head("Sau khóa học")}<p class="lead">{e(c["outcome"])}</p>{extra}</div>'
                        f'<div class="card"><p class="tagline">Khóa tiếp theo</p><h3><a href="{nxt["slug"]}">Khóa {nxt["num"]}. {e(nxt["short"])}</a></h3><p>{e(nxt["card"])}</p></div></div>')
        body += cta('Đăng ký khóa học', 'Gửi thông tin, Lab sẽ liên hệ về lịch khai giảng, hình thức học và học phí.', href=q, label='Đăng ký')
        out(c['slug'], page(c['slug'], c['short'], c['lead'][:155], 'courses', body))


# ---------------------------------------------------------------- Về Lab
def build_about():
    body = page_hero('Giới thiệu Pitech Lab',
                     'Pitech Lab là đơn vị nghiên cứu và phát triển thuộc Innotech Solutions, làm ba việc gắn với nhau: nghiên cứu trí tuệ nhân tạo, phát triển sản phẩm và đào tạo kỹ sư AI.',
                     [('index.html', 'Trang chủ'), (None, 'Giới thiệu')])
    body += section(f'''<div class="split"><div>{head('Nghiên cứu, sản phẩm và đào tạo đi cùng nhau')}</div><div>
<p>Kết quả nghiên cứu về tìm kiếm ảnh, hệ gợi ý, hệ đa tác tử và AIoT được đưa vào sản phẩm như WebDoc Genadata và PoseAI. Các sản phẩm đó trở thành nơi học viên thực hành: khóa Kỹ sư AI chạy toàn bộ bài tập trên WebDoc Genadata.</p>
<p>Lab tham gia các đề tài của Quỹ Phát triển khoa học và công nghệ Quốc gia (NAFOSTED) và đề tài cấp Bộ, công bố tại các tạp chí, hội nghị trong nước và quốc tế.</p>
<ul class="stat-line" style="margin-top:28px"><li><strong>3</strong><span>hướng nghiên cứu</span></li><li><strong>3</strong><span>sản phẩm</span></li><li><strong>6</strong><span>khóa học</span></li><li><strong>5</strong><span>thành viên chính</span></li></ul>
</div></div>''')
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
<ul class="stat-line" style="margin:24px 0"><li><strong>10</strong><span>đề tài cấp Nhà nước, Bộ, Thành phố</span></li><li><strong>27</strong><span>công bố, 10 bài SCIE/Scopus</span></li><li><strong>2</strong><span>tiến sĩ đã hướng dẫn</span></li></ul>
<button class="btn btn-primary" type="button" data-dialog="hoso-0">Xem lý lịch khoa học</button></div></div>''')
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
    out('team.html', page('team.html', 'Đội ngũ', 'Đội ngũ Pitech Lab: TS. Ngô Hoàng Huy, TS. Trần Trung, Ngô Nguyên Khôi, ThS. Phạm Thị Ngọc, TS. Nguyễn Trịnh Nguyên.', 'about', body))


def build_partners():
    body = page_hero('Đối tác', 'Pitech Lab hợp tác với doanh nghiệp, nền tảng đào tạo và tổ chức nghiên cứu để đưa công nghệ vào bài toán thật.',
                     [('index.html', 'Trang chủ'), (None, 'Đối tác')])
    body += section(cards([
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
                     [('index.html', 'Trang chủ'), (None, 'Hoạt động')])
    body += section('<div class="filter" data-for="act-list" role="group" aria-label="Lọc theo loại">'
                    '<button type="button" data-type="all" aria-pressed="true">Tất cả</button>'
                    '<button type="button" data-type="cong-bo" aria-pressed="false">Công bố</button>'
                    '<button type="button" data-type="de-tai" aria-pressed="false">Đề tài</button>'
                    '<button type="button" data-type="dao-tao" aria-pressed="false">Đào tạo</button></div>' + activity_list(ACTIVITIES, 'act-list'))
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
    body += section(head('Vị trí thực tập') + cards([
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
    out('thuc-tap.html', page('thuc-tap.html', 'Thực tập', 'Chương trình thực tập 8–12 tuần tại Pitech Lab: AI và dữ liệu, backend, frontend, full-stack, kiểm thử, UI/UX.', 'activity', body))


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
    out('training-software-development.html', redirect('thuc-tap.html', 'Thực tập'))
    out('blog.html', redirect('hoat-dong.html', 'Công bố và đề tài'))
    out('blog-detail.html', redirect('hoat-dong.html', 'Công bố và đề tài'))


if __name__ == '__main__':
    for f in (build_index, build_research, build_products, build_webdoc, build_poseai, build_face, build_courses,
              build_about, build_team, build_partners, build_activity, build_internship, build_contact, build_404, build_redirects):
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
