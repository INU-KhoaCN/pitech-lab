run('#danh-sach', async () => {
  const [data, lab] = await Promise.all([doc('doi-tac'), doc('lab')]);
  $('#danh-sach').append(...data.doiTac.map((d) => row(d.ten, [
    h('p', { class: 'sub' }, d.vaiTro),
    d.logo && h('img', { class: 'partner-logo', src: d.logo, alt: `Logo ${d.ten}`, loading: 'lazy' }),
  ].filter(Boolean), paras(d.moTa), links(d.lienKet))));
  $('#hop-tac div').append(h('ul', { class: 'list' }, data.hinhThuc.map((x) => h('li', {}, h('h3', {}, x.ten), h('p', {}, x.moTa)))));
  const { email } = lab.lienHe;
  if (email) $('#hop-tac div').append(h('p', { class: 'more' }, 'Gửi đề xuất hợp tác tới ', h('a', { href: `mailto:${email}` }, email), '.'));
});
