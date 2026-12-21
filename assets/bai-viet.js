run('#danh-sach', async () => {
  const posts = sortPosts(await doc('bai-viet'));
  const kinds = ['Tất cả', ...new Set(posts.map((p) => p.loai))];
  const buttons = kinds.map((kind) => h('button', { type: 'button', onclick: () => show(kind) }, kind));
  function show(kind) {
    buttons.forEach((b) => b.setAttribute('aria-pressed', b.textContent === kind));
    $('#danh-sach').replaceChildren(h('ul', { class: 'list post-list' }, posts.filter((p) => kind === kinds[0] || p.loai === kind).map(postItem)));
  }
  if (kinds.length > 2) $('#bo-loc').append(...buttons);
  show(kinds[0]);
});
