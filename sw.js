// Chạy nền trong trình duyệt. Mỗi tệp của trang được so mã băm với bản gốc trên GitHub;
// tệp không khớp thì bỏ và lấy bản gốc để hiển thị.
importScripts('cau-hinh.js');

const { khoGoc, nhanh } = self.CAU_HINH;
const API = 'https://api.github.com';
const RAW = 'https://raw.githubusercontent.com';
const KHO = 'pitech-lab-ban-goc';
// Hỏi lại GitHub sau mỗi 15 giây. Câu hỏi kèm ETag: nếu bản gốc không đổi, GitHub trả 304
// và lần hỏi đó không bị tính vào giới hạn 60 lần/giờ.
const HAN = 15 * 1000;
const GOC = new URL('./', self.location.href);
const KHOA_DANH_SACH = new URL('__danh-sach__', GOC).href;

const KIEU = {
  html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8',
  svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp',
  woff2: 'font/woff2', ico: 'image/x-icon', gif: 'image/gif', json: 'application/json; charset=utf-8', pdf: 'application/pdf', txt: 'text/plain; charset=utf-8', md: 'text/plain; charset=utf-8',
};

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil(self.clients.claim()));

// Mã băm theo cách Git tính cho từng tệp
async function maBam(buf) {
  const dau = new TextEncoder().encode(`blob ${buf.byteLength}\0`);
  const all = new Uint8Array(dau.length + buf.byteLength);
  all.set(dau); all.set(new Uint8Array(buf), dau.length);
  const hash = await crypto.subtle.digest('SHA-1', all);
  return [...new Uint8Array(hash)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

// Danh sách { đường dẫn: mã băm } của bản gốc. GitHub không trả lời thì dùng danh sách đã lưu.
let danhSach = null;
let dangLay = null;
async function layDanhSach() {
  const kho = await caches.open(KHO);
  danhSach ??= await kho.match(KHOA_DANH_SACH).then((r) => r?.json()) ?? null;
  if (danhSach && Date.now() - danhSach.luc < HAN) return danhSach;
  dangLay ??= (async () => {
    try {
      const headers = danhSach?.etag ? { 'If-None-Match': danhSach.etag } : {};
      const res = await fetch(`${API}/repos/${khoGoc}/git/trees/${encodeURIComponent(nhanh)}?recursive=1`, { cache: 'no-store', headers, signal: AbortSignal.timeout(6000) });
      if (res.status === 304 && danhSach) { danhSach.luc = Date.now(); throw null; }
      if (!res.ok) throw new Error(`GitHub trả về HTTP ${res.status}`);
      const cay = await res.json();
      const tep = Object.fromEntries(cay.tree.filter((x) => x.type === 'blob').map((x) => [x.path, x.sha]));
      if (cay.truncated || !tep['index.html']) throw new Error('Danh sách bản gốc không đầy đủ');
      danhSach = { phienBan: cay.sha, tep, luc: Date.now(), etag: res.headers.get('ETag') };
      await donKho(kho, tep);
    } catch (err) {
      if (err) {
        console.warn('Không lấy được danh sách bản gốc:', err.message);
        if (danhSach) danhSach.luc = Date.now() + 60000; // GitHub lỗi hoặc hết lượt: dùng bản đã lưu, thử lại sau
      }
    }
    if (danhSach) await kho.put(KHOA_DANH_SACH, new Response(JSON.stringify(danhSach)));
  })().finally(() => { dangLay = null; });
  await dangLay;
  return danhSach;
}

const khoaTep = (sha) => new URL(`__tep__/${sha}`, GOC).href;
async function donKho(kho, tep) {
  const giu = new Set([KHOA_DANH_SACH, ...Object.values(tep).map(khoaTep)]);
  for (const req of await kho.keys()) if (!giu.has(req.url)) await kho.delete(req);
}

async function taiVaKiemTra(url, sha, headers = {}) {
  try {
    const res = await fetch(url, { cache: 'no-cache', credentials: 'omit', headers, signal: AbortSignal.timeout(15000) });
    if (!res.ok) return null;
    const buf = await res.arrayBuffer();
    return (await maBam(buf)) === sha ? buf : null;
  } catch { return null; }
}

const diaChiGoc = (ten) => `${RAW}/${khoGoc}/${encodeURIComponent(nhanh)}/${ten.split('/').map(encodeURIComponent).join('/')}`;

// Thứ tự: bản đã kiểm tra trong máy, tệp trên máy chủ (nếu khớp), rồi bản gốc trên GitHub.
async function layTep(ten, sha) {
  const kho = await caches.open(KHO);
  const san = await kho.match(khoaTep(sha));
  if (san) return san;
  let buf = await taiVaKiemTra(new URL(ten, GOC), sha);
  if (!buf) {
    console.warn(`Tệp ${ten} trên máy chủ khác bản gốc, đang lấy lại từ GitHub.`);
    // raw.githubusercontent.com có thể giữ tệp cũ vài phút sau khi push; khi đó lấy đúng tệp theo mã băm.
    buf = await taiVaKiemTra(diaChiGoc(ten), sha)
      ?? await taiVaKiemTra(`${API}/repos/${khoGoc}/git/blobs/${sha}`, sha, { Accept: 'application/vnd.github.raw' });
  }
  if (!buf) return null;
  const res = new Response(buf, { headers: { 'Content-Type': KIEU[ten.split('.').pop().toLowerCase()] ?? 'application/octet-stream' } });
  await kho.put(khoaTep(sha), res.clone());
  return res;
}

// Địa chỉ không có đuôi (vd. khoa-hoc) được hiểu là tệp khoa-hoc.html, giống cách GitHub Pages phục vụ.
function tenTep(url, ds) {
  let ten = decodeURIComponent(url.pathname.slice(GOC.pathname.length));
  if (ten === '' || ten.endsWith('/')) ten += 'index.html';
  if (ds && !ds.tep[ten] && ds.tep[`${ten}.html`]) ten += '.html';
  return ten;
}

async function traLoi(request) {
  const url = new URL(request.url);
  const ds = await layDanhSach();
  if (!ds) return fetch(request); // chưa từng liên hệ được với GitHub: không có gì để so
  const ten = tenTep(url, ds);
  const sha = ds.tep[ten];
  if (sha) {
    const res = await layTep(ten, sha);
    if (res) return res;
    return new Response('Nội dung trên máy chủ khác bản gốc và chưa tải được bản gốc. Hãy thử lại sau ít phút.',
      { status: 503, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  }
  const trang404 = request.mode === 'navigate' && ds.tep['404.html'] && await layTep('404.html', ds.tep['404.html']);
  return trang404 ? new Response(trang404.body, { status: 404, headers: trang404.headers }) : new Response(null, { status: 404 });
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);
  if (!khoGoc || request.method !== 'GET' || url.origin !== GOC.origin || !url.pathname.startsWith(GOC.pathname)) return;
  // Video, âm thanh và yêu cầu theo đoạn (Range) đi thẳng tới máy chủ để trình duyệt tua được
  if (request.headers.has('range') || request.destination === 'video' || request.destination === 'audio' || /\.(mp4|webm|mp3|pdf)$/i.test(url.pathname)) return;
  event.respondWith(traLoi(request));
});

// Trang đang mở hỏi: bản gốc đang là phiên bản nào, và tệp HTML trên máy chủ có bị sửa không?
self.addEventListener('message', (event) => {
  event.waitUntil((async () => {
    const ds = await layDanhSach();
    if (!ds) return event.ports[0].postMessage(null);
    let biSua = false;
    if (event.data.kiemTraTrang) {
      const ten = tenTep(new URL(event.data.kiemTraTrang), ds);
      biSua = !ds.tep[ten] || !(await taiVaKiemTra(new URL(ten, GOC), ds.tep[ten]));
    }
    event.ports[0].postMessage({ phienBan: ds.phienBan, biSua });
  })());
});
