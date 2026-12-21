// Minh họa gợi ý cho nhóm: ba người xếp hạng, phép đếm Borda gộp thành một thứ tự chung.

const COLORS = { 'Ninh Bình': '#F4B63F', 'Mộc Châu': '#83D3B3', 'Hạ Long': '#8CC4FF', 'Ba Vì': '#F58C86', 'Tam Đảo': '#D9C8F5' };
const people = [
  { name: 'An', order: ['Ninh Bình', 'Hạ Long', 'Tam Đảo', 'Mộc Châu', 'Ba Vì'] },
  { name: 'Bình', order: ['Mộc Châu', 'Ninh Bình', 'Ba Vì', 'Tam Đảo', 'Hạ Long'] },
  { name: 'Chi', order: ['Hạ Long', 'Mộc Châu', 'Ninh Bình', 'Ba Vì', 'Tam Đảo'] },
];
const places = Object.keys(COLORS);

// Hạng 1 được 4 điểm, hạng 5 được 0 điểm. Bằng điểm thì xét số lần đứng đầu, rồi theo thứ tự chữ cái.
function borda(orders) {
  const total = new Map(orders[0].map((x) => [x, { points: 0, firsts: 0 }]));
  for (const order of orders) order.forEach((x, i) => {
    total.get(x).points += order.length - 1 - i;
    if (i === 0) total.get(x).firsts += 1;
  });
  return [...total].map(([name, t]) => ({ name, ...t }))
    .sort((a, b) => b.points - a.points || b.firsts - a.firsts || a.name.localeCompare(b.name, 'vi'));
}

function voteDemo(root) {
  const NS = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('viewBox', '0 0 400 500');
  svg.setAttribute('preserveAspectRatio', 'none');
  svg.setAttribute('aria-hidden', 'true');
  const paths = new Map(places.map((place) => {
    const path = document.createElementNS(NS, 'path');
    path.setAttribute('stroke', COLORS[place]);
    svg.append(path);
    return [place, path];
  }));
  const result = h('p', { class: 'vote-result', 'aria-live': 'polite' });
  const board = h('div', { class: 'vote-board' }, svg);
  const chips = new Map();

  people.forEach((person, col) => places.forEach((place) => {
    const chip = h('button', { class: 'chip', type: 'button', onclick: () => {
      const i = person.order.indexOf(place);
      if (i > 0) [person.order[i - 1], person.order[i]] = [person.order[i], person.order[i - 1]];
      draw();
    } }, place);
    chips.set(`${col}|${place}`, chip);
  }));
  places.forEach((place) => chips.set(`3|${place}`, h('div', { class: 'chip sum' }, h('span', {}, place), h('small'))));
  for (const [key, chip] of chips) {
    const [col, place] = key.split('|');
    chip.style.left = `${Number(col) * 25 + 12.5}%`;
    chip.style.background = COLORS[place];
  }

  function draw() {
    const group = borda(people.map((p) => p.order));
    const columns = [...people.map((p) => p.order), group.map((g) => g.name)];
    for (const place of places) {
      const ranks = columns.map((c) => c.indexOf(place));
      ranks.forEach((rank, col) => {
        const chip = chips.get(`${col}|${place}`);
        chip.style.top = `${rank * 20 + 10}%`;
        if (col < 3) chip.setAttribute('aria-label', rank ? `${people[col].name} xếp ${place} hạng ${rank + 1}. Bấm để đưa lên hạng ${rank}` : `${people[col].name} xếp ${place} hạng 1`);
      });
      chips.get(`3|${place}`).lastChild.textContent = `${group.find((g) => g.name === place).points} điểm`;
      const pt = ranks.map((r, c) => [c * 100 + 50, r * 100 + 50]);
      paths.get(place).setAttribute('d', `M${pt[0]}` + pt.slice(1).map(([x, y], i) => `C${pt[i][0] + 50},${pt[i][1]} ${x - 50},${y} ${x},${y}`).join(''));
    }
    result.textContent = `Lựa chọn của cả nhóm: ${group[0].name}, ${group[0].points} trên 12 điểm.`;
  }

  // Thứ tự trong DOM theo thứ hạng ban đầu để người dùng bàn phím đi từ trên xuống.
  people.forEach((p, col) => p.order.forEach((place) => board.append(chips.get(`${col}|${place}`))));
  places.forEach((place) => board.append(chips.get(`3|${place}`)));
  root.append(
    h('p', { class: 'vote-help' }, 'Thử một hệ thống gợi ý cho nhóm: ba người chọn nơi đi chơi. Bấm vào một tên để đưa lên một bậc, thứ tự của cả nhóm sẽ thay đổi.'),
    h('div', { class: 'vote-heads' }, [...people.map((p) => p.name), 'Cả nhóm'].map((n) => h('span', {}, n))), board, result);
  draw();
}
