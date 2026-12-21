run('#danh-sach', async () => {
  const items = await doc('san-pham');
  $('#danh-sach').append(...items.map((x) => row(x.ten, h('p', { class: 'sub' }, x.trangThai), paras(x.moTa),
    x.anh && h('img', { src: x.anh, alt: x.ten, loading: 'lazy' }), tags(x.congNghe), links(x.lienKet))));
});
