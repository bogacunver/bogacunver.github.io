// Loaded in <head> without defer, so the right theme is set before anything is drawn.
(() => {
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: light)');
  const saved = () => { try { return localStorage.getItem('theme'); } catch { return null; } };
  const apply = () => {
    root.dataset.theme = saved() ?? (system.matches ? 'day' : 'night');
    const button = document.querySelector('.theme');
    if (button) button.textContent = root.dataset.theme === 'day' ? 'Night' : 'Day';
  };
  apply();
  system.addEventListener('change', apply);
  document.addEventListener('DOMContentLoaded', () => {
    apply();
    document.querySelector('.theme').addEventListener('click', () => {
      const next = root.dataset.theme === 'day' ? 'night' : 'day';
      root.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch {}
      document.querySelector('.theme').textContent = next === 'day' ? 'Night' : 'Day';
    });
  });
})();
