// Một đoạn là chuỗi văn bản, hoặc { "muc": tiêu đề }, { "ds": [...] }, { "anh": đường dẫn, "chuThich": ... }
const block = (b) => typeof b === 'string' ? h('p', {}, b)
  : b.muc ? h('h2', {}, b.muc)
  : b.ds ? h('ul', {}, b.ds.map((x) => h('li', {}, x)))
  : b.anh ? h('figure', {}, h('img', { src: b.anh, alt: b.chuThich ?? '', loading: 'lazy' }), b.chuThich && h('figcaption', {}, b.chuThich)) : '';
run('#bai', async () => {
  const id = new URLSearchParams(location.search).get('id');
  const post = (await doc('bai-viet')).find((p) => p.id === id);
  const back = h('a', { href: 'bai-viet.html' }, 'Tất cả bài viết');
  if (!post) return $('#bai').append(h('h1', {}, 'Không tìm thấy bài viết'), h('p', {}, 'Bài có thể đã được đổi tên hoặc gỡ xuống.'), back);
  document.title = document.title.replace('Bài viết', post.tieuDe);
  $('#bai').append(back, h('h1', {}, post.tieuDe),
    h('p', { class: 'sub' }, [post.loai, ngay(post.ngay), post.tacGia].filter(Boolean).join(', ')),
    h('p', { class: 'lead' }, post.tomTat), ...post.noiDung.map(block));
});
