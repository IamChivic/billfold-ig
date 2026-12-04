/* Blog feed. Every card is in the markup, so the page is crawlable and works with
   JavaScript off — all nine posts simply visible. With JS on, the feed shows one
   batch and Load more reveals the next in place: no page reload, no duplicated
   markup, nothing to fetch, so the pagination works offline too. */
(() => {
 const btn = document.getElementById('moreBtn');
 const list = document.getElementById('grid');
 const note = document.getElementById('moreNote');
 if (!btn || !list || !note) return;

 const PER = 6;                       /* two rows of three on a desktop */
 const items = Array.from(list.children);
 const plural = n => (n === 1 ? 'post' : 'posts');
 let shown = PER;

 const paint = () => {
  items.forEach((el, i) => { el.hidden = i >= shown; });
  const left = items.length - shown;
  btn.hidden = left <= 0;
  btn.textContent = left ? 'Load ' + Math.min(PER, left) + ' more ' + plural(Math.min(PER, left)) : '';
  note.textContent = 'Showing ' + shown + ' of ' + items.length + ' ' + plural(items.length);
 };

 btn.addEventListener('click', () => {
  const from = shown;
  shown = Math.min(items.length, shown + PER);
  paint();
  /* the button disappears with the last batch, so move focus rather than dropping
     it on the body: the first newly revealed card is where the eye already is */
  const link = items[from] && items[from].querySelector('.pc-title a');
  if (link) link.focus();
 });

 paint();
})();
