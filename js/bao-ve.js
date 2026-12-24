// Trình duyệt có thể giữ trang cũ tới 10 phút (GitHub Pages đặt vậy). So mã phiên bản của trang
// với phien-ban.txt mới nhất; khác thì tải lại một lần.
(async () => {
  try {
    const cua = document.querySelector('meta[name="phien-ban"]')?.content;
    if (!cua || !location.protocol.startsWith('http')) return;
    const res = await fetch(`phien-ban.txt?t=${Date.now()}`, { cache: 'no-store' });
    if (!res.ok) return;
    const moi = (await res.text()).trim();
    if (moi && moi !== cua && sessionStorage.getItem('pb-da-tai') !== moi) {
      sessionStorage.setItem('pb-da-tai', moi);
      location.reload();
    }
  } catch {}
})();

// Cài phần kiểm tra chạy nền (sw.js) và tải lại trang khi bản gốc thay đổi.
(async () => {
  if (!self.CAU_HINH.khoGoc || !('serviceWorker' in navigator) || !location.protocol.startsWith('http')) return;
  const lanDau = !navigator.serviceWorker.controller;
  try {
    await navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' });
    const reg = await navigator.serviceWorker.ready;
    const hoi = (data) => new Promise((resolve) => {
      const kenh = new MessageChannel();
      kenh.port1.onmessage = (e) => resolve(e.data);
      reg.active.postMessage(data, [kenh.port2]);
    });
    // Lần đầu, trang được tải trước khi có phần kiểm tra: soát lại, bị sửa thì tải lại bản đúng.
    let hienTai = await hoi(lanDau ? { kiemTraTrang: location.href.split(/[?#]/)[0] } : {});
    if (hienTai?.biSua) return location.reload();
    const theoDoi = async () => {
      if (document.hidden) return;
      const moi = await hoi({});
      if (hienTai && moi && moi.phienBan !== hienTai.phienBan) location.reload();
      hienTai ??= moi;
    };
    setInterval(theoDoi, 20000);
    document.addEventListener('visibilitychange', theoDoi);
  } catch (err) { console.warn('Không bật được phần tự lấy lại nội dung:', err); }
})();
