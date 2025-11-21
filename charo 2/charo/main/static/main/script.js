// Glow animation for brand text for index 
const brandText = document.querySelector('.brand');

function glowEffect() {
  if (!brandText) return; // Prevent error if not found
  brandText.style.textShadow = '0 0 25px rgba(255, 255, 255, 0.7)';
  setTimeout(() => {
    brandText.style.textShadow = '0 0 5px rgba(255, 255, 255, 0.3)';
  }, 800);
}

// Repeat glow effect every 2 seconds
setInterval(glowEffect, 2000);

// Optional: fade hero text slightly while scrolling
window.addEventListener('scroll', () => {
  const heroText = document.querySelector('.hero-text');
  const scrollY = window.scrollY;
  if (heroText) {
    heroText.style.opacity = 1 - scrollY / 400;
  }
});

// about.js — Interactive features for About Us page

// Fade-in animation as you scroll
const fadeItems = document.querySelectorAll('.about-text h2, .about-text h3, .about-text p, .about-text ul, .member-link');

const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.2 });

fadeItems.forEach(item => observer.observe(item));

// Waving hand — faster when hovered
const hand = document.querySelector('.hand');
if (hand) {
  hand.addEventListener('mouseenter', () => hand.style.animationDuration = '0.6s');
  hand.addEventListener('mouseleave', () => hand.style.animationDuration = '1.5s');
}

// Logo glow toggle when clicked
const logo = document.querySelector('.about-logo img');
if (logo) {
  logo.addEventListener('click', () => logo.classList.toggle('pulse'));
}

