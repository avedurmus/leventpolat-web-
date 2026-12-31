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
async function handleFormSubmit(event) {
  event.preventDefault();

  const form = document.getElementById('contact-form');
  const button = document.getElementById('form-submit-button');
  const value = (id) => document.getElementById(id).value.trim();
  const data = {
    name: value('form-name'),
    company: value('form-company'),
    email: value('form-email'),
    phone: value('form-phone'),
    message: value('form-message'),
    website: value('form-website')
  };

  // Basic validation
  if (!data.name || !data.company || !data.email || !data.phone || !data.message) {
    alert('Lütfen tüm alanları doldurunuz.');
    return;
  }

  const buttonText = button.textContent;
  button.disabled = true;
  button.textContent = 'Gönderiliyor...';
  document.getElementById('form-error').hidden = true;

  let sent = false;
  try {
    const response = await fetch('/api/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
      signal: AbortSignal.timeout(30000)
    });
    sent = response.ok;
  } catch (err) {
    sent = false;
  }

  button.disabled = false;
  button.textContent = buttonText;

  if (sent) {
    showFormSuccess(form, data);
  } else {
    showFormError(data);
  }
}

// Only shown after the server confirms that the e-mail was sent
function showFormSuccess(form, data) {
  const fields = Array.from(form.childNodes);
  const panel = document.createElement('div');
  panel.style.cssText = 'text-align: center; padding: 3rem 1.5rem; color: var(--color-text-light);';
  panel.innerHTML = `
    <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="var(--color-gold)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-bottom: 1.5rem;">
      <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
      <polyline points="22 4 12 14.01 9 11.01"></polyline>
    </svg>
    <h3 style="font-family: var(--font-display); font-size: 1.6rem; margin-bottom: 1rem; color: var(--color-gold-light);">Başvurunuz Alınmıştır</h3>
    <p style="font-size: 0.95rem; color: var(--color-text-muted); line-height: 1.6; margin-bottom: 2rem;"></p>
    <button type="button" class="btn btn-secondary" style="font-size: 0.8rem; padding: 0.6rem 1.5rem;">Yeni Başvuru Gönder</button>
  `;
  panel.querySelector('p').textContent =
    `Sayın ${data.name}, ${data.company} firması için konkordato ön analiz talebiniz tarafımıza iletilmiştir. Av. Levent Polat talebinizi inceleyerek en kısa sürede sizinle iletişime geçecektir.`;
  panel.querySelector('button').addEventListener('click', () => {
    form.replaceChildren(...fields);
    form.reset();
  });
  form.replaceChildren(panel);
}

// Keeps what the visitor typed and offers the same message as an e-mail draft
function showFormError(data) {
  const body = [
    `Ad Soyad: ${data.name}`,
    `Şirket: ${data.company}`,
    `E-posta: ${data.email}`,
    `Telefon: ${data.phone}`,
    '',
    // Long mailto links are cut off by some mail apps
    data.message.slice(0, 1200)
  ].join('\r\n');
  document.getElementById('form-error-mail').href =
    `mailto:avleventpolat@gmail.com?subject=${encodeURIComponent('Ön analiz başvurusu: ' + data.company)}&body=${encodeURIComponent(body)}`;
  document.getElementById('form-error').hidden = false;
}
