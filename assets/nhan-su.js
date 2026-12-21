run('#danh-sach', async () => {
  const people = await doc('nhan-su');
  $('#danh-sach').append(...people.map((p) => row(p.ten, [
    h('p', { class: 'sub' }, p.vaiTro),
    p.anh && h('img', { class: 'person-photo', src: p.anh, alt: `Ảnh ${p.ten}`, loading: 'lazy' }),
  ].filter(Boolean), paras(p.gioiThieu), tags(p.linhVuc), links(p.lienKet))));
});
