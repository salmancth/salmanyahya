/* A film from YouTube is fetched only when someone asks for it. */
document.addEventListener('click', e => {
  const b = e.target.closest('.yt .play'); if (!b) return; const f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&rel=0'; f.title = b.dataset.title; f.allow = 'autoplay; fullscreen; picture-in-picture'; f.allowFullscreen = true; b.replaceWith(f); f.focus();
});
