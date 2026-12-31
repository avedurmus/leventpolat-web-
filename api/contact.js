// Ön analiz formunu e-posta ile iletir.
// Gerekli Vercel ortam değişkenleri:
//   SMTP_USER  gönderen Gmail adresi
//   SMTP_PASS  bu hesabın Google "uygulama şifresi"
const nodemailer = require('nodemailer');

const RECIPIENT = 'avleventpolat@gmail.com';
const LIMITS = { name: 150, company: 200, email: 200, phone: 40, message: 5000 };

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ error: 'method_not_allowed' });
  }
  // JSON zorunluluğu, başka sitelerden yapılan form gönderimlerini tarayıcıda engeller.
  if (!String(req.headers['content-type'] || '').startsWith('application/json')) {
    return res.status(415).json({ error: 'unsupported_media_type' });
  }

  let body;
  try {
    body = req.body;
  } catch {
    body = null;
  }
  if (!body || typeof body !== 'object') {
    return res.status(400).json({ error: 'invalid_request' });
  }

  const data = {};
  for (const [field, max] of Object.entries(LIMITS)) {
    let value = typeof body[field] === 'string' ? body[field].trim() : '';
    if (field !== 'message') value = value.replace(/\s+/g, ' ');
    if (!value || value.length > max) {
      return res.status(400).json({ error: 'invalid_field', field });
    }
    data[field] = value;
  }
  if (!/^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]+$/.test(data.email)) {
    return res.status(400).json({ error: 'invalid_field', field: 'email' });
  }

  // Ziyaretçiye görünmeyen alan doluysa gönderen bir bottur.
  if (body.website) {
    return res.status(400).json({ error: 'invalid_request' });
  }

  const { SMTP_USER, SMTP_PASS } = process.env;
  if (!SMTP_USER || !SMTP_PASS) {
    console.error('contact: SMTP_USER / SMTP_PASS tanımlı değil');
    return res.status(503).json({ error: 'not_configured' });
  }

  try {
    const transport = nodemailer.createTransport({
      host: 'smtp.gmail.com',
      port: 465,
      secure: true,
      auth: { user: SMTP_USER, pass: SMTP_PASS },
      connectionTimeout: 8000,
      greetingTimeout: 8000,
      socketTimeout: 10000,
    });
    await transport.sendMail({
      from: { name: 'Web Sitesi Başvuru Formu', address: SMTP_USER },
      to: RECIPIENT,
      replyTo: { name: data.name, address: data.email },
      subject: `Ön analiz başvurusu: ${data.company}`,
      text: [
        `Ad Soyad: ${data.name}`,
        `Şirket: ${data.company}`,
        `E-posta: ${data.email}`,
        `Telefon: ${data.phone}`,
        '',
        'Mesaj:',
        data.message,
      ].join('\n'),
    });
  } catch (err) {
    // Başvuru içeriği kayıtlara yazılmaz.
    console.error('contact: e-posta gönderilemedi', err && err.code, err && err.responseCode);
    return res.status(502).json({ error: 'send_failed' });
  }

  return res.status(200).json({ ok: true });
};
