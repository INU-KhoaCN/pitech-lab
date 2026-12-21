run('#danh-sach', async () => {
  const data = await doc('nghien-cuu');
  $('#danh-sach').append(...data.huong.map((x) => row(x.ten, null, paras(x.noiDung), tags(x.tuKhoa))));
  if (!data.deTai.length) return $('#de-tai').remove();
  $('#de-tai div').append(h('ul', { class: 'list' }, data.deTai.map((d) => h('li', {}, h('h3', {}, d.ten), h('p', { class: 'sub' }, d.thongTin)))));
});
