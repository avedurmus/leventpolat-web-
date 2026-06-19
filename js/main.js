// Translucent navbar on scroll
window.addEventListener('scroll', () => {
  const navbar = document.getElementById('navbar');
  if (window.scrollY > 50) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
});

// Mobile menu toggle
const navToggle = document.getElementById('nav-toggle');
const navLinks = document.getElementById('nav-links');

if (navToggle && navLinks) {
  navToggle.addEventListener('click', () => {
    navLinks.classList.toggle('active');
    
    // Animate hamburger to X
    const spans = navToggle.querySelectorAll('span');
    spans.forEach((span, index) => {
      span.classList.toggle(`active-span-${index + 1}`);
    });
    
    // Basic rotation animations for the hamburger lines
    if (navLinks.classList.contains('active')) {
      spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
      spans[1].style.opacity = '0';
      spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
    } else {
      spans[0].style.transform = 'none';
      spans[1].style.opacity = '1';
      spans[2].style.transform = 'none';
    }
  });

  // Close menu on link click
  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      navLinks.classList.remove('active');
      const spans = navToggle.querySelectorAll('span');
      spans[0].style.transform = 'none';
      spans[1].style.opacity = '1';
      spans[2].style.transform = 'none';
    });
  });
}

// Timeline accordion toggle
function toggleTimeline(stageNumber) {
  const items = document.querySelectorAll('.timeline-item');
  const targetId = `stage-${stageNumber}`;
  
  items.forEach(item => {
    if (item.id === targetId) {
      const isActive = item.classList.contains('active');
      if (isActive) {
        item.classList.remove('active');
      } else {
        item.classList.add('active');
      }
    } else {
      // Close other items (Accordion behavior)
      item.classList.remove('active');
    }
  });
}

// Form submission handler
function handleFormSubmit(event) {
  event.preventDefault();
  
  const name = document.getElementById('form-name').value;
  const company = document.getElementById('form-company').value;
  const email = document.getElementById('form-email').value;
  const phone = document.getElementById('form-phone').value;
  const message = document.getElementById('form-message').value;
  
  // Basic validation
  if (!name || !company || !email || !phone || !message) {
    alert('Lütfen tüm alanları doldurunuz.');
    return;
  }
  
  // Showcase success feedback
  const form = document.getElementById('contact-form');
  const originalHTML = form.innerHTML;
  
  form.innerHTML = `
    <div style="text-align: center; padding: 3rem 1.5rem; color: var(--color-text-light);">
      <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="var(--color-gold)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-bottom: 1.5rem;">
        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
        <polyline points="22 4 12 14.01 9 11.01"></polyline>
      </svg>
      <h3 style="font-family: var(--font-display); font-size: 1.6rem; margin-bottom: 1rem; color: var(--color-gold-light);">Başvurunuz Alınmıştır</h3>
      <p style="font-size: 0.95rem; color: var(--color-text-muted); line-height: 1.6; margin-bottom: 2rem;">
        Sayın ${name}, ${company} firması için konkordato ön analiz talebiniz başarıyla kaydedilmiştir. Av. Levent Polat ve Av. Emre Durmuş talebinizi inceleyerek en kısa sürede sizinle iletişime geçecektir.
      </p>
      <button type="button" class="btn btn-secondary" onclick="resetForm()" style="font-size: 0.8rem; padding: 0.6rem 1.5rem;">Yeni Başvuru Gönder</button>
    </div>
  `;
  
  // Attach reset function to window to make it accessible
  window.resetForm = function() {
    form.innerHTML = originalHTML;
  };
}
