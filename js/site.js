// Pitech Lab: menu, chế độ sáng/tối, form gửi qua email, hồ sơ, bộ lọc và hình không gian nhúng.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* bỏ qua */ } },
  };

  /* ---------- Sáng / tối ---------- */
  const root = document.documentElement;
  $$('.theme-btn').forEach((b) => b.addEventListener('click', () => {
    const dark = root.dataset.theme !== 'dark';
    root.dataset.theme = dark ? 'dark' : 'light';
    store.set('pitech-theme', root.dataset.theme);
    b.setAttribute('aria-pressed', String(dark));
    window.dispatchEvent(new Event('themechange'));
  }));

  /* ---------- Năm mới: hiện các phần có data-tu / data-den trong khoảng ngày ---------- */
  const nay = new Date();
  $$('[data-tu][data-den]').forEach((el) => {
    const tu = new Date(el.dataset.tu + 'T00:00:00');
    const den = new Date(el.dataset.den + 'T00:00:00');
    if (!(nay >= tu && nay < den)) return;
    let dong = false;
    try { dong = el.classList.contains('nm-bar') && sessionStorage.getItem('nm-dong') === '1'; } catch { /* bỏ qua */ }
    if (dong) return;
    el.hidden = false;
    root.classList.add('nam-moi');
  });
  $$('.nm-dong').forEach((b) => b.addEventListener('click', () => {
    b.closest('.nm-bar').hidden = true;
    try { sessionStorage.setItem('nm-dong', '1'); } catch { /* bỏ qua */ }
  }));

  $$('.nam-ht').forEach((el) => { el.textContent = String(new Date().getFullYear()); });

  /* ---------- Lượt xem trang và từng mục (dịch vụ đếm công khai, không gửi dữ liệu cá nhân) ---------- */
  (() => {
    const API = 'https://countapi.mileshilliard.com/api/v1/';
    const dev = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
    const NS = dev ? 'pitechlab_dev_' : 'pitechlab_';
    const sach = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase()
      .replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '').slice(0, 48);
    const trang = sach(location.pathname.split('/').pop().replace(/\.html$/, '')) || 'index';
    const fmt = new Intl.NumberFormat('vi-VN');
    const MAT = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>';
    const dem = async (khoa) => {
      const k = NS + khoa;
      let daDem = false;
      try { daDem = sessionStorage.getItem('lx:' + k) === '1'; } catch { /* bỏ qua */ }
      const r = await fetch(API + (daDem ? 'get/' : 'hit/') + k, { cache: 'no-store' });
      if (!r.ok) throw new Error(String(r.status));
      const j = await r.json();
      try { sessionStorage.setItem('lx:' + k, '1'); } catch { /* bỏ qua */ }
      const n = parseInt(j.value, 10);
      if (!Number.isFinite(n)) throw new Error('nan');
      return n;
    };
    const huy = (el) => el.remove();
    const gan = (el, n, nhan) => {
      el.innerHTML = MAT + '<b>' + fmt.format(n) + '</b><span>' + nhan + '</span>';
      el.setAttribute('aria-label', fmt.format(n) + ' ' + nhan);
      el.classList.add('co');
    };
    const tao = (lop) => { const s = document.createElement('span'); s.className = 'luot-xem ' + lop; s.setAttribute('role', 'note'); return s; };

    // Lượt xem cả trang
    const oTrang = tao('luot-xem--trang');
    const crumbs = $('.page-hero .crumbs');
    if (crumbs) crumbs.append(oTrang);
    else if ($('main .hero')) { const g = document.createElement('div'); g.className = 'wrap lx-goc'; g.append(oTrang); $('main .hero').prepend(g); }
    else $('main')?.prepend(oTrang);
    dem('trang_' + trang).then((n) => gan(oTrang, n, 'lượt xem trang')).catch(() => { oTrang.closest('.lx-goc')?.remove(); huy(oTrang); });

    // Lượt xem từng mục: đếm khi mục hiện ra trên màn hình lần đầu
    const tieuDe = $$('main .section-head h2, main .direction h2, main .nm-head h2');
    if (!tieuDe.length || !('IntersectionObserver' in window)) return;
    const daDung = new Set();
    const io = new IntersectionObserver((ds) => ds.forEach((d) => {
      if (!d.isIntersecting) return;
      io.unobserve(d.target);
      const h = d.target;
      const goc = h.closest('[id]');
      let khoa = sach((goc && goc.tagName !== 'MAIN' ? goc.id + '_' : '') + h.textContent);
      while (daDung.has(khoa)) khoa += '_2';
      daDung.add(khoa);
      const o = tao('luot-xem--muc');
      // Đặt cuối khối tiêu đề (sau đoạn mô tả), không chen giữa tiêu đề và mô tả
      h.parentElement.append(o);
      dem('muc_' + trang + '__' + khoa).then((n) => gan(o, n, 'lượt xem')).catch(() => huy(o));
    }), { threshold: 0.6 });
    tieuDe.forEach((h) => io.observe(h));
  })();

  /* ---------- Menu ---------- */
  const menuBtn = $('.menu-btn');
  menuBtn?.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    menuBtn.setAttribute('aria-expanded', String(open));
  });
  const closeAll = (except) => $$('.nav-item.open').forEach((li) => {
    if (li === except) return;
    li.classList.remove('open');
    $('.nav-link', li)?.setAttribute('aria-expanded', 'false');
  });
  $$('.nav-item > .nav-link').forEach((btn) => btn.addEventListener('click', (e) => {
    e.stopPropagation();
    const li = btn.parentElement;
    closeAll(li);
    const open = li.classList.toggle('open');
    btn.setAttribute('aria-expanded', String(open));
  }));
  document.addEventListener('click', (e) => { if (!e.target.closest('.nav-item')) closeAll(); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    closeAll();
    if (document.body.classList.contains('menu-open')) { document.body.classList.remove('menu-open'); menuBtn?.setAttribute('aria-expanded', 'false'); menuBtn?.focus(); }
  });

  /* ---------- Form: soạn email gửi tới Lab (trang tĩnh, không có máy chủ) ---------- */
  $$('form[data-mailto]').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const lines = [];
    for (const [k, v] of data) {
      const label = form.querySelector(`[name="${k}"]`)?.dataset.label || k;
      if (String(v).trim()) lines.push(`${label}: ${v}`);
    }
    const subject = (form.dataset.subject || 'Liên hệ Pitech Lab') + (data.get('khoa_hoc') ? ` – ${data.get('khoa_hoc')}` : '');
    location.href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
    const msg = form.querySelector('.form-status');
    if (msg) msg.textContent = 'Ứng dụng email của bạn đã mở với nội dung điền sẵn. Bấm Gửi trong ứng dụng email để hoàn tất.';
  }));

  // Mở từ nút "Đăng ký khóa học": điền sẵn khóa học và chủ đề.
  const khoa = new URLSearchParams(location.search).get('khoa');
  const sel = $('#f-khoa_hoc');
  if (khoa && sel) {
    if (![...sel.options].some((o) => o.text === khoa)) sel.add(new Option(khoa));
    sel.value = khoa;
    const cd = $('#f-chu_de');
    if (cd) cd.value = 'Đăng ký khóa học';
  }

  /* ---------- Hồ sơ thành viên ---------- */
  $$('[data-dialog]').forEach((b) => b.addEventListener('click', () => {
    const d = document.getElementById(b.dataset.dialog);
    if (d?.showModal) d.showModal();
  }));
  $$('dialog.profile').forEach((d) => {
    d.addEventListener('click', (e) => { if (e.target === d) d.close(); });
    $('.close', d)?.addEventListener('click', () => d.close());
  });

  /* ---------- Bộ lọc hoạt động ---------- */
  // Hai bộ lọc (loại, lĩnh vực) cùng tác động lên một danh sách; chọn lĩnh vực thì chỉ còn công bố.
  const boLoc = {};
  const apDung = (list) => {
    const st = boLoc[list.id] || {};
    $$('li', list).forEach((li) => {
      li.hidden = !Object.entries(st).every(([k, v]) => v === 'all' || (li.dataset[k] || '').split(' ').includes(v));
    });
  };
  $$('.filter').forEach((bar) => {
    const list = document.getElementById(bar.dataset.for);
    const key = bar.dataset.key || 'type';
    bar.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (!b || !list) return;
      $$('button', bar).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      (boLoc[list.id] ||= {})[key] = b.dataset.val || b.dataset.type;
      apDung(list);
    });
  });
  // Áp bộ lọc từ địa chỉ, ví dụ hoat-dong?type=cong-bo&year=2026 hoặc ?award=best-paper
  const thamSo = new URLSearchParams(location.search);
  let coLoc = false;
  $$('.filter').forEach((bar) => {
    const v = thamSo.get(bar.dataset.key || 'type');
    const b = v && $(`button[data-val="${CSS.escape(v)}"]`, bar);
    if (b) { b.click(); coLoc = true; }
  });
  const dichDen = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const el = id && document.getElementById(id);
    if (!el) return;
    if (el.hidden) $$('.filter').forEach((bar) => $('button[data-val="all"]', bar)?.click());
    if (el.matches('.timeline > li')) { $$('.timeline > li.dang-chon').forEach((x) => x.classList.remove('dang-chon')); el.classList.add('dang-chon'); }
    requestAnimationFrame(() => el.scrollIntoView({ block: el.matches('li') ? 'center' : 'start' }));
  };
  if (coLoc || location.hash) dichDen();
  addEventListener('hashchange', dichDen);

  /* ---------- Không gian nhúng: truy vấn và các láng giềng gần nhất ---------- */
  const canvas = $('#embed-canvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let rnd = 7;
  const rand = () => { rnd = (rnd * 16807) % 2147483647; return (rnd - 1) / 2147483646; };
  const gauss = () => { let u = 0, v = 0; while (!u) u = rand(); while (!v) v = rand(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
  // Ba cụm nằm trên ba đường cong (đa tạp một chiều), tương ứng ba hướng nghiên cứu.
  const pts = [];
  const arcs = [
    { c: 0, cx: .30, cy: .34, r: .17, a0: 2.6, a1: 5.4 },
    { c: 1, cx: .70, cy: .40, r: .15, a0: -1.1, a1: 1.9 },
    { c: 2, cx: .48, cy: .74, r: .19, a0: 3.5, a1: 6.0 },
  ];
  arcs.forEach((a) => {
    for (let i = 0; i < 70; i++) {
      const t = a.a0 + (a.a1 - a.a0) * rand();
      pts.push({ c: a.c, x: a.cx + Math.cos(t) * a.r + gauss() * .016, y: a.cy + Math.sin(t) * a.r * .8 + gauss() * .016 });
    }
  });
  const css = () => getComputedStyle(root);
  let colors;
  const readColors = () => {
    const s = css();
    colors = { c: [s.getPropertyValue('--cobalt').trim(), s.getPropertyValue('--jade').trim(), s.getPropertyValue('--amber').trim()], ink: s.getPropertyValue('--ink').trim(), paper: s.getPropertyValue('--paper').trim() };
  };
  readColors();
  window.addEventListener('themechange', () => { readColors(); if (reduce || !running) draw(performance.now()); });

  let W = 0, H = 0, dpr = 1;
  const size = () => {
    const r = canvas.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = r.width; H = r.height;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  const K = 7;
  const draw = (t) => {
    ctx.clearRect(0, 0, W, H);
    const s = t / 1000;
    // Điểm truy vấn đi chậm qua cả ba cụm.
    const q = { x: .5 + Math.cos(s * .23) * .24 + Math.cos(s * .61) * .04, y: .5 + Math.sin(s * .31) * .2 };
    const d = pts.map((p) => ({ p, d: Math.hypot(p.x - q.x, (p.y - q.y) * H / W) })).sort((a, b) => a.d - b.d);
    const near = new Set(d.slice(0, K).map((o) => o.p));
    const qx = q.x * W, qy = q.y * H;
    ctx.lineWidth = 1.2;
    d.slice(0, K).forEach(({ p }, i) => {
      ctx.strokeStyle = colors.c[p.c];
      ctx.globalAlpha = .75 - i * .07;
      ctx.beginPath(); ctx.moveTo(qx, qy); ctx.lineTo(p.x * W, p.y * H); ctx.stroke();
    });
    ctx.globalAlpha = 1;
    pts.forEach((p) => {
      const on = near.has(p);
      ctx.fillStyle = colors.c[p.c];
      ctx.globalAlpha = on ? 1 : .55;
      ctx.beginPath(); ctx.arc(p.x * W, p.y * H, on ? 4.6 : 3, 0, Math.PI * 2); ctx.fill();
    });
    ctx.globalAlpha = 1;
    ctx.fillStyle = colors.paper; ctx.strokeStyle = colors.ink; ctx.lineWidth = 2.2;
    ctx.beginPath(); ctx.arc(qx, qy, 7.5, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    ctx.fillStyle = colors.ink;
    ctx.beginPath(); ctx.arc(qx, qy, 2.4, 0, Math.PI * 2); ctx.fill();
  };
  let running = false, raf = 0;
  const loop = (t) => { draw(t); raf = requestAnimationFrame(loop); };
  const start = () => { if (reduce || running) return; running = true; raf = requestAnimationFrame(loop); };
  const stop = () => { running = false; cancelAnimationFrame(raf); };
  size(); draw(12000);
  new ResizeObserver(() => { size(); draw(performance.now()); }).observe(canvas);
  new IntersectionObserver(([en]) => (en.isIntersecting ? start() : stop())).observe(canvas);
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
})();

// Pháo hoa nhỏ cạnh lời chúc năm mới: pháo bay lên, nổ thành hạt rơi theo trọng lực rồi mờ dần
(() => {
  const cv = document.querySelector('.nm-phao canvas');
  if (!cv || !cv.getContext) return;
  const ctx = cv.getContext('2d');
  const MAU = ['#f6c46a', '#ffe1a0', '#7fe0c8', '#ff9e7a', '#ffffff'];
  const giam = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let W = 0, H = 0, phao = [], hat = [], cho = 0, tr = 0;
  const doKich = () => {
    const r = cv.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2);
    W = r.width; H = r.height;
    cv.width = Math.round(W * d); cv.height = Math.round(H * d);
    ctx.setTransform(d, 0, 0, d, 0, 0);
  };
  const ban = () => {
    const x = W * (0.2 + Math.random() * 0.6);
    phao.push({ x, y: H + 2, vy: -(H * 0.045 + Math.random() * H * 0.012), dinh: H * (0.34 + Math.random() * 0.22),
                mau: MAU[Math.floor(Math.random() * 4)] });
  };
  const no = (p) => {
    const n = 26 + Math.floor(Math.random() * 12), v = H * 0.024;
    for (let i = 0; i < n; i++) {
      const g = (Math.PI * 2 * i) / n + Math.random() * 0.2, t = v * (0.6 + Math.random() * 0.5);
      hat.push({ x: p.x, y: p.y, vx: Math.cos(g) * t, vy: Math.sin(g) * t, song: 1, mau: Math.random() < 0.25 ? '#ffffff' : p.mau });
    }
  };
  const ve = () => {
    ctx.globalCompositeOperation = 'destination-out';
    ctx.fillStyle = 'rgba(0,0,0,.28)';
    ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'lighter';
    if (--cho <= 0) { ban(); cho = (giam ? 70 : 28) + Math.floor(Math.random() * 26); }
    phao = phao.filter((p) => {
      p.y += p.vy; p.vy *= 0.985;
      ctx.fillStyle = p.mau; ctx.beginPath(); ctx.arc(p.x, p.y, 1.4, 0, 7); ctx.fill();
      if (p.y <= p.dinh) { no(p); return false; }
      return true;
    });
    hat = hat.filter((h) => {
      h.x += h.vx; h.y += h.vy; h.vx *= 0.96; h.vy = h.vy * 0.96 + 0.035; h.song -= 0.016;
      if (h.song <= 0) return false;
      ctx.globalAlpha = h.song; ctx.fillStyle = h.mau;
      ctx.beginPath(); ctx.arc(h.x, h.y, 1.3, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
      return true;
    });
  };
  const vong = () => { tr = 0; if (!document.hidden && cv.offsetParent) ve(); tr = requestAnimationFrame(vong); };
  const batDau = () => {
    doKich();
    // Máy bật giảm chuyển động (Windows hay tắt sẵn): vẫn chạy nhưng thưa và chậm hơn; người xem có thể đóng thanh chúc mừng
    ban(); tr = requestAnimationFrame(vong);
  };
  const bar = cv.closest('.nm-bar');
  const thu = () => { if (bar && bar.hidden) return setTimeout(thu, 400); batDau(); };
  thu();
  addEventListener('resize', () => doKich());
})();

// Căn đều hai bên cho đoạn văn đủ rộng (rộng từ khoảng 26 lần cỡ chữ, tức chừng 55 ký tự trở lên mỗi dòng) và dài từ hai dòng.
// Cột hẹp (thẻ thông tin, điện thoại) giữ căn trái để không có khoảng trắng lớn giữa hai chữ.
(() => {
  const CHON = 'main p, main li, main dd, main blockquote, main figcaption, .site-footer p';
  const BO = '.crumbs, .nav, .filter, .chips, .tags, .actions, .hero-facts, .luot-xem, .doi-tuong, .bang-khoa, .stat, .nm-stat, .cb-slide-nut, .facts, .course-facts, button, .btn';
  const ap = () => {
    document.querySelectorAll(CHON).forEach((el) => {
      if (el.closest(BO)) { el.classList.remove('can-deu'); return; }
      const cs = getComputedStyle(el), fs = parseFloat(cs.fontSize) || 16;
      const lh = parseFloat(cs.lineHeight) || fs * 1.5;
      const rong = el.clientWidth / fs >= 26, dai = el.clientHeight >= lh * 1.8;
      el.classList.toggle('can-deu', rong && dai);
    });
  };
  let h = 0;
  addEventListener('resize', () => { clearTimeout(h); h = setTimeout(ap, 150); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(ap); else ap();
  ap();
})();

// Sự kiện: sau ngày kết thúc (data-den), thẻ chuyển sang "Đã diễn ra"; trên trang chủ và trang sản phẩm thì ẩn
(() => {
  const homNay = new Date(); homNay.setHours(0, 0, 0, 0);
  const qua = (el) => { const d = new Date((el.dataset.den || '') + 'T23:59:59'); return !isNaN(d) && d < homNay; };
  const da = document.querySelector('.sk-ds[data-sk="da"]');
  document.querySelectorAll('.su-kien[data-den]').forEach((el) => {
    if (!qua(el)) return;
    el.classList.add('da-qua');
    const n = el.querySelector('.sk-nhan'); if (n) n.textContent = 'Đã diễn ra';
    if (da && el.closest('.sk-ds[data-sk="sap"]')) da.prepend(el);
    else if (!da) el.remove();
  });
  document.querySelectorAll('.sk-ds--gon').forEach((ds) => { if (!ds.children.length) ds.closest('.section')?.remove(); });
  const sap = document.querySelector('.sk-ds[data-sk="sap"]');
  if (sap && !sap.children.length) sap.insertAdjacentHTML('afterend', '<p class="muted">Hiện chưa có sự kiện sắp diễn ra.</p>');
})();
