const revealObs = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); revealObs.unobserve(e.target); } });
  }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => revealObs.observe(el));

  const bar     = document.getElementById('progress-bar');
  const backTop = document.getElementById('back-top');
  const hdr     = document.getElementById('mainHeader');
  window.addEventListener('scroll', () => {
    const s = window.scrollY, t = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.width = (s / t * 100) + '%';
    backTop.classList.toggle('show', s > 400);
    hdr.classList.toggle('scrolled', s > 60);
  }, { passive: true });
  backTop.addEventListener('click', e => { e.preventDefault(); window.scrollTo({ top:0, behavior:'smooth' }); });
