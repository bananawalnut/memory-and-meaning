// Search stays in the browser, including when the reader is opened offline.
(() => {
  const library = document.getElementById('library').closest('article');
  const search = library.querySelector('input[type=search]');
  const result = library.querySelector('output');
  const blocks = Array.from(library.querySelectorAll('h2,h3,.tablebox'));
  const rows = Array.from(library.querySelectorAll('tbody tr'));
  const normal = text => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '');
  const texts = rows.map(row => {
    const fields = row.querySelector('[data-search]')?.dataset.search || '';
    return normal(row.textContent + ' ' + fields);
  });
  function filter() {
    const terms = normal(search.value).split(/\s+/).filter(Boolean);
    let count = 0;
    rows.forEach((row, i) => {
      row.hidden = !terms.every(term => texts[i].includes(term));
      if (!row.hidden) count++;
    });
    let topicVisible = false, sectionVisible = false;
    for (let i = blocks.length - 1; i >= 0; i--) {
      const el = blocks[i];
      if (el.tagName === 'H2') {
        el.hidden = !sectionVisible;
        sectionVisible = false;
      } else if (el.tagName === 'H3') {
        el.hidden = !topicVisible;
      } else {
        topicVisible = !!el.querySelector('tbody tr:not([hidden])');
        el.hidden = !topicVisible;
        sectionVisible ||= topicVisible;
      }
    }
    result.textContent = count + ' of ' + rows.length + ' resources';
  }
  search.addEventListener('input', filter);
  library.querySelector('button').addEventListener('click', () => {
    search.value = '';
    filter();
    search.focus();
  });
  library.querySelector('.search').hidden = false;
  filter();
})();
