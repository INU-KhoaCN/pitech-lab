// Phần dùng chung cho mọi trang: menu, chân trang, đọc dữ liệu.
const MENU = [
  ['index.html', 'Giới thiệu'], ['nghien-cuu.html', 'Nghiên cứu'], ['nhan-su.html', 'Nhân sự'],
  ['doi-tac.html', 'Đối tác'], ['san-pham.html', 'Sản phẩm'], ['bai-viet.html', 'Bài viết'],
];

// Tạo phần tử. Chữ luôn được chèn dạng văn bản, không bao giờ dùng innerHTML,
// nên nội dung trong tệp dữ liệu không thể biến thành mã chạy trên trang.
function h(tag, props = {}, ...children) {
  const el = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value === undefined || value === null || value === false) continue;
    if (key.startsWith('on')) el.addEventListener(key.slice(2), value);
    else if (key === 'href' || key === 'src') { if (safeUrl(value)) el.setAttribute(key, value); }
    else el.setAttribute(key, value === true ? '' : value);
  }
  el.append(...children.flat(Infinity).filter((c) => c !== undefined && c !== null && c !== false));
  return el;
}

function safeUrl(value) {
  try { return ['http:', 'https:', 'mailto:', 'tel:', location.protocol].includes(new URL(value, location.href).protocol); } catch { return false; }
}

const $ = (selector) => document.querySelector(selector);
const doc = (name) => {
  if (!DU_LIEU[name]) throw new Error(`Không đọc được data/${name}.js`);
  return DU_LIEU[name];
};
const paras = (list = []) => list.map((text) => h('p', {}, text));
const tags = (list) => list?.length ? h('ul', { class: 'tags' }, list.map((t) => h('li', {}, t))) : null;
const links = (list) => list?.length ? h('div', { class: 'links' }, list.map((l) => h('a', { href: l.url }, l.ten))) : null;
const row = (title, sub, ...body) => h('section', { class: 'row' },
  h('div', {}, h('h2', {}, title), sub), h('div', { class: 'row-body' }, body));
const ngay = (iso) => { const [y, m, d] = iso.split('-'); return `${Number(d)}/${Number(m)}/${y}`; };
const postItem = (post) => h('li', {},
  h('h3', {}, h('a', { href: `chi-tiet.html?id=${encodeURIComponent(post.id)}` }, post.tieuDe)),
  h('p', { class: 'sub' }, `${post.loai}, ${ngay(post.ngay)}`), h('p', {}, post.tomTat));
const sortPosts = (posts) => [...posts].sort((a, b) => b.ngay.localeCompare(a.ngay));

// Chạy phần dựng nội dung của từng trang và báo lỗi rõ ràng nếu không tải được.
async function run(target, build) {
  try { await build(); } catch (err) {
    console.error(err);
    $(target).replaceChildren(h('div', { class: 'state' },
      h('p', {}, 'Không tải được nội dung. Hãy tải lại trang. Nếu vừa sửa dữ liệu, hãy kiểm tra dấu phẩy và dấu ngoặc trong thư mục data.'),
      h('div', { class: 'filters' }, h('button', { type: 'button', onclick: () => location.reload() }, 'Thử lại'))));
  }
}

function shell() {
  const here = document.body.dataset.trang;
  const active = here === 'chi-tiet.html' ? 'bai-viet.html' : here;
  const nav = h('nav', { id: 'menu', 'aria-label': 'Menu chính' }, h('ul', {}, MENU.map(([file, label]) =>
    h('li', {}, h('a', { href: file, 'aria-current': file === active && 'page' }, label)))));
  const button = h('button', { class: 'menu-btn', type: 'button', 'aria-expanded': 'false', 'aria-controls': 'menu',
    onclick: () => {
      const isOpen = nav.classList.toggle('open');
      button.setAttribute('aria-expanded', isOpen);
      button.textContent = isOpen ? 'Đóng' : 'Menu';
    } }, 'Menu');
  const name = h('span');
  $('#dau-trang').append(h('div', { class: 'wrap' },
    h('a', { class: 'brand', href: 'index.html' },
      h('img', { src: 'assets/images/bieu-tuong.svg', alt: '', width: 36, height: 36 }), name), button, nav));

  const site = doc('lab');
  name.textContent = site.ten;
  document.title = `${document.title} | ${site.ten}`;
  const { diaChi, email, dienThoai } = site.lienHe;
  $('#chan-trang').append(h('div', { class: 'wrap' },
    h('div', {}, h('strong', {}, site.ten), h('p', {}, site.donVi)),
    h('div', {},
      diaChi && h('p', {}, diaChi),
      email && h('p', {}, h('a', { href: `mailto:${email}` }, email)),
      dienThoai && h('p', {}, h('a', { href: `tel:${dienThoai.replace(/\s/g, '')}` }, dienThoai)))));
}

try { shell(); } catch (err) { console.error(err); }
