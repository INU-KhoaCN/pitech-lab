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
    setInterval(theoDoi, 30000);
    document.addEventListener('visibilitychange', theoDoi);
  } catch (err) { console.warn('Không bật được phần tự lấy lại nội dung:', err); }
})();
