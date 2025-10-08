
// Telegram WebApp theme hookup (optional)
if (window.Telegram && window.Telegram.WebApp) {
  const tg = window.Telegram.WebApp;
  tg.expand();
  if (tg.colorScheme === 'dark') {
    document.documentElement.classList.add('tg-dark');
  }
}

// Toggle active chip (UI only)
document.querySelectorAll('.chip').forEach(ch => {
  ch.addEventListener('click', () => {
    document.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
    ch.classList.add('active');
    // could refetch /api/cases here if categories truly filter
  });
});
