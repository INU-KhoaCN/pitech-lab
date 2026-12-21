voteDemo($('#bo-phieu'));
run('#gioi-thieu', async () => {
  const [lab, huong, posts] = await Promise.all([doc('lab'), doc('nghien-cuu'), doc('bai-viet')]);
  $('#gioi-thieu-ngan').textContent = lab.gioiThieuNgan;
  $('#gioi-thieu').append(...paras(lab.gioiThieu));
  $('#huong').append(h('ul', { class: 'list' }, huong.huong.map((x) => h('li', {}, h('h3', {}, x.ten), h('p', {}, x.tomTat)))),
    h('p', { class: 'more' }, h('a', { href: 'nghien-cuu.html' }, 'Xem chi tiết các hướng nghiên cứu')));
  $('#bai-moi').append(h('ul', { class: 'list' }, sortPosts(posts).slice(0, 3).map(postItem)),
    h('p', { class: 'more' }, h('a', { href: 'bai-viet.html' }, 'Xem tất cả bài viết')));
});
