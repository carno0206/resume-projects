const root = document.documentElement;
const theme = document.getElementById('theme');
function setTheme(dark) {
  root.dataset.theme = dark ? 'dark' : 'light';
  root.setAttribute('data-bs-theme', dark ? 'dark' : 'light');
  theme.setAttribute('aria-pressed', String(dark));
  theme.textContent = dark ? 'Light mode' : 'Dark mode';
}
let saved;
try { saved = localStorage.getItem('portfolio-theme'); } catch {}
setTheme(saved ? saved === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches);
theme.addEventListener('click', () => {
  const dark = root.dataset.theme !== 'dark';
  setTheme(dark);
  try { localStorage.setItem('portfolio-theme', dark ? 'dark' : 'light'); } catch {}
});
const input = document.getElementById('project-search');
if (input) {
  const cards = [...document.querySelectorAll('#project-list > div')];
  const filter = () => {
    let count = 0;
    for (const card of cards) {
      card.hidden = !card.textContent.toLowerCase().includes(input.value.trim().toLowerCase());
      if (!card.hidden) count++;
    }
    document.getElementById('project-count').textContent = count + ' projects found';
  };
  input.addEventListener('input', filter);
  filter();
}
