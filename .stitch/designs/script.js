// ── NAV SCROLL EFFECT ─────────────────────────────────────
const navHeader = document.getElementById('nav-header');
function updateNavBg() {
  const isLight = document.documentElement.classList.contains('light-mode');
  if (window.scrollY > 60) {
    navHeader.style.background = isLight ? 'rgba(255,255,255,0.98)' : 'rgba(10,10,10,0.97)';
  } else {
    navHeader.style.background = '';
  }
}
window.addEventListener('scroll', updateNavBg);

// ── CATEGORY PILLS ────────────────────────────────────────
document.querySelectorAll('.category-pill').forEach(pill => {
  pill.addEventListener('click', e => {
    document.querySelectorAll('.category-pill').forEach(p => p.classList.remove('active'));
    e.currentTarget.classList.add('active');
  });
});

// ── COLOR SWATCHES ────────────────────────────────────────
document.querySelectorAll('.product-colors').forEach(group => {
  group.querySelectorAll('.color-dot').forEach(dot => {
    dot.addEventListener('click', e => {
      group.querySelectorAll('.color-dot').forEach(d => d.classList.remove('active'));
      e.currentTarget.classList.add('active');
    });
  });
});

// ── NEWSLETTER FORM ───────────────────────────────────────
const newsletterForm = document.getElementById('newsletter-form');
if (newsletterForm) {
  newsletterForm.addEventListener('submit', e => {
    e.preventDefault();
    const input = document.getElementById('newsletter-email');
    const btn   = document.getElementById('newsletter-submit');
    if (input && input.value.includes('@')) {
      btn.textContent = '✓ Subscribed!';
      btn.style.background = '#2ecc71';
      btn.style.color = '#fff';
      input.value = '';
      setTimeout(() => {
        btn.textContent = 'Subscribe';
        btn.style.background = '';
        btn.style.color = '';
      }, 3000);
    }
  });
}

// ── INTERSECTION OBSERVER FADE-INS ────────────────────────
const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.product-card, .collection-card, .feature-split-content').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(32px)';
  el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
  observer.observe(el);
});

// ── QUICK ADD FEEDBACK ────────────────────────────────────
document.querySelectorAll('.quick-add-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const original = btn.textContent;
    btn.textContent = 'Added ✓';
    btn.style.background = '#2ecc71';
    setTimeout(() => {
      btn.textContent = original;
      btn.style.background = '';
    }, 1800);
  });
});

// ── THEME TOGGLE ──────────────────────────────────────────
const themeToggle = document.getElementById('themeToggle');
const root = document.documentElement;
if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    root.classList.toggle('light-mode');
    themeToggle.textContent = root.classList.contains('light-mode') ? '☀' : '☾';
    updateNavBg();
  });
}
