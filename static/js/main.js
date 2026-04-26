/* StudySchool - Main JavaScript */

// ── Navbar Scroll Effect ──────────────────────────
window.addEventListener('scroll', () => {
  const nav = document.getElementById('navbar');
  if (nav) {
    nav.classList.toggle('scrolled', window.scrollY > 20);
  }
});

// ── Mobile Nav Toggle ─────────────────────────────
function toggleNav() {
  document.getElementById('navLinks').classList.toggle('open');
}

// ── Sidebar Toggle (Lesson page) ──────────────────
function toggleSidebar() {
  const sidebar = document.getElementById('lessonSidebar');
  if (sidebar) sidebar.classList.toggle('open');
}

// ── Load Navbar Dropdown ──────────────────────────
document.addEventListener('DOMContentLoaded', function () {
  const dropdown = document.getElementById('coursesDropdown');
  if (!dropdown) return;

  let loaded = false;
  const toggle = document.querySelector('.dropdown-toggle');
  if (toggle) {
    // Load categories from DOM on hover
    const navDropdown = toggle.closest('.nav-dropdown');
    if (navDropdown) {
      navDropdown.addEventListener('mouseenter', () => {
        if (!loaded) {
          loaded = true;
          fetch('/api/kategoriyalar')
            .then(r => r.json())
            .then(data => {
              dropdown.innerHTML = data.map(cat =>
                `<a href="/kategoriya/${cat.slug}" class="dropdown-item">
                  <span class="dropdown-item-icon">${cat.icon}</span>
                  <span>${cat.name}</span>
                </a>`
              ).join('');
            })
            .catch(() => {
              dropdown.innerHTML = '<div class="dropdown-loading">Xato yuz berdi</div>';
            });
        }
      });
    }
  }
});

// ── Smooth Reveal Animation ───────────────────────
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
      }
    });
  },
  { threshold: 0.1 }
);

document.querySelectorAll('.feature-card, .category-card, .course-card, .path-step').forEach(el => {
  el.classList.add('reveal');
  observer.observe(el);
});

// ── Keyboard Shortcuts ─────────────────────────────
document.addEventListener('keydown', (e) => {
  // Focus search on Ctrl+K or /
  if ((e.ctrlKey && e.key === 'k') || (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA')) {
    e.preventDefault();
    const searchInput = document.querySelector('.nav-search-input');
    if (searchInput) {
      searchInput.focus();
      searchInput.select();
    }
  }

  // Escape closes mobile nav
  if (e.key === 'Escape') {
    const navLinks = document.getElementById('navLinks');
    if (navLinks) navLinks.classList.remove('open');
    const sidebar = document.getElementById('lessonSidebar');
    if (sidebar) sidebar.classList.remove('open');
  }
});

// ── Add reveal styles dynamically ─────────────────
const style = document.createElement('style');
style.textContent = `
  .reveal {
    opacity: 0;
    transform: translateY(24px);
    transition: opacity 0.5s ease, transform 0.5s ease;
  }
  .reveal.visible {
    opacity: 1;
    transform: translateY(0);
  }
`;
document.head.appendChild(style);
