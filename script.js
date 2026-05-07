// Floors By Ferg — interactivity

// Update year in footer
document.getElementById('year').textContent = new Date().getFullYear();

// Mobile menu toggle
const menuToggle = document.getElementById('menuToggle');
const mobileMenu = document.getElementById('mobileMenu');

menuToggle.addEventListener('click', () => {
  const isActive = menuToggle.classList.toggle('active');
  mobileMenu.classList.toggle('active');
  menuToggle.setAttribute('aria-expanded', isActive ? 'true' : 'false');
  mobileMenu.setAttribute('aria-hidden', isActive ? 'false' : 'true');
});

// Close mobile menu when a link is clicked
mobileMenu.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    menuToggle.classList.remove('active');
    mobileMenu.classList.remove('active');
    menuToggle.setAttribute('aria-expanded', 'false');
    mobileMenu.setAttribute('aria-hidden', 'true');
  });
});

// Contact form — opens user's email client with the data prefilled
// (Easy upgrade later: swap for Formspree, Netlify Forms, or Vercel API route)
const form = document.getElementById('contactForm');
const note = document.getElementById('formNote');

form.addEventListener('submit', (e) => {
  e.preventDefault();

  const data = new FormData(form);
  const name = (data.get('name') || '').toString().trim();
  const phone = (data.get('phone') || '').toString().trim();
  const email = (data.get('email') || '').toString().trim();
  const type = (data.get('type') || '').toString().trim();
  const message = (data.get('message') || '').toString().trim();

  // Build a clean SMS to the business — works on mobile,
  // and falls back to a tel link on desktop.
  const body =
    `New estimate request from ${name}\n` +
    `Phone: ${phone}\n` +
    (email ? `Email: ${email}\n` : '') +
    `Flooring: ${type}\n` +
    (message ? `\nDetails:\n${message}` : '');

  const smsLink = `sms:+15626319194?&body=${encodeURIComponent(body)}`;
  window.location.href = smsLink;

  note.textContent = `Thanks ${name}! Opening your messages app to send the request to (562) 631-9194.`;
  note.classList.add('form-note--success');
  form.reset();
});

// Subtle reveal on scroll for service cards & process steps
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
);

document.querySelectorAll('.service-card, .process__step').forEach((el, i) => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = `opacity 0.7s cubic-bezier(0.22, 1, 0.36, 1) ${i * 80}ms, transform 0.7s cubic-bezier(0.22, 1, 0.36, 1) ${i * 80}ms`;
  observer.observe(el);
});
