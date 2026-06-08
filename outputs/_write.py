import pathlib

html = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>生日邀请函 · 6月19日</title>
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --gold: #c9a96e;
    --gold-light: #e8d5a3;
    --maroon: #8b2e3e;
    --maroon-deep: #5c1a28;
    --cream: #fdf8f0;
    --text: #3d2e2a;
    --text-light: #6b5a53;
  }

  body {
    font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans SC", system-ui, -apple-system, sans-serif;
    background: var(--cream);
    color: var(--text);
    line-height: 1.7;
    overflow-x: hidden;
  }

  /* Hero */
  .hero {
    position: relative;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(160deg, #5c1a28 0%, #8b2e3e 40%, #6b1d2f 100%);
    overflow: hidden;
  }
  .hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(ellipse at 50% 30%, rgba(201,169,110,0.25) 0%, transparent 60%),
                radial-gradient(ellipse at 80% 70%, rgba(232,213,163,0.12) 0%, transparent 50%);
  }
  .particles {
    position: absolute;
    inset: 0;
    pointer-events: none;
  }
  .particle {
    position: absolute;
    background: var(--gold-light);
    border-radius: 50%;
    animation: floatUp linear infinite;
    opacity: 0;
  }
  @keyframes floatUp {
    0%   { transform: translateY(0) scale(0); opacity: 0; }
    10%  { opacity: 0.8; }
    50%  { opacity: 0.5; }
    90%  { opacity: 0.1; }
    100% { transform: translateY(-110vh) scale(1.2); opacity: 0; }
  }
  .hero-card {
    position: relative;
    text-align: center;
    padding: 60px 48px;
    max-width: 520px;
    width: 90%;
    background: rgba(253,248,240,0.06);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(201,169,110,0.25);
    border-radius: 4px;
  }
  .hero-photo-frame {
    width: 130px;
    height: 130px;
    border-radius: 50%;
    margin: 0 auto 28px;
    padding: 3px;
    background: linear-gradient(135deg, var(--gold), var(--gold-light), var(--gold));
    position: relative;
    aspect-ratio: 1;
  }
  .hero-photo-frame::after {
    content: "";
    position: absolute;
    inset: 3px;
    border-radius: 50%;
    border: 1px solid rgba(255,255,255,0.15);
    pointer-events: none;
  }
  .hero-photo {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
    display: block;
  }
  .hero-photo-placeholder {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    background: rgba(253,248,240,0.08);
    display: flex;
    align-items: center;
    justify-content: center;
    color: rgba(255,255,255,0.35);
  }
  .hero-photo-placeholder svg {
    width: 40px;
    height: 40px;
    opacity: 0.5;
  }
  .hero-eyebrow {
    font-size: 14px;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: var(--gold-light);
    margin-bottom: 20px;
  }
  .hero-h1 {
    font-size: clamp(40px, 8vw, 72px);
    font-weight: 700;
    color: #fff;
    letter-spacing: 4px;
    margin-bottom: 8px;
  }
  .hero-sub {
    font-size: 18px;
    color: var(--gold-light);
    letter-spacing: 2px;
    margin-bottom: 36px;
  }
  .hero-divider {
    width: 60px;
    height: 1px;
    background: var(--gold);
    margin: 0 auto 32px;
  }
  .hero-date {
    font-size: 48px;
    font-weight: 300;
    color: #fff;
    letter-spacing: 2px;
  }
  .hero-date span {
    font-size: 20px;
    font-weight: 400;
    color: var(--gold-light);
    display: block;
    margin-top: 4px;
    letter-spacing: 4px;
  }
  .scroll-hint {
    position: absolute;
    bottom: 40px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    color: var(--gold-light);
    font-size: 12px;
    letter-spacing: 3px;
    animation: bounce 2s ease-in-out infinite;
  }
  .scroll-hint::after {
    content: "";
    width: 1px;
    height: 32px;
    background: var(--gold-light);
    opacity: 0.5;
  }
  @keyframes bounce {
    0%, 100% { transform: translateX(-50%) translateY(0); }
    50% { transform: translateX(-50%) translateY(8px); }
  }

  /* Section */
  .section {
    padding: 80px 24px;
    max-width: 720px;
    margin: 0 auto;
  }
  .section-title {
    font-size: 14px;
    letter-spacing: 6px;
    text-transform: uppercase;
    color: var(--maroon);
    text-align: center;
    margin-bottom: 40px;
  }

  /* Info cards */
  .info-grid {
    display: grid;
    gap: 20px;
  }
  .info-card {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    padding: 28px;
    background: #fff;
    border: 1px solid rgba(201,169,110,0.3);
    border-radius: 2px;
    transition: box-shadow 0.3s;
  }
  .info-card:hover {
    box-shadow: 0 4px 24px rgba(0,0,0,0.06);
  }
  .info-icon {
    flex-shrink: 0;
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, var(--maroon), var(--maroon-deep));
    border-radius: 50%;
    color: var(--gold-light);
  }
  .info-icon svg { width: 20px; height: 20px; }
  .info-label {
    font-size: 12px;
    letter-spacing: 3px;
    color: var(--maroon);
    text-transform: uppercase;
    margin-bottom: 4px;
  }
  .info-value {
    font-size: 17px;
    color: var(--text);
    font-weight: 500;
  }
  .info-value small {
    display: block;
    font-size: 13px;
    color: var(--text-light);
    font-weight: 400;
    margin-top: 2px;
  }

  /* Map */
  .map-wrap {
    margin-top: 32px;
    border: 1px solid rgba(201,169,110,0.3);
    border-radius: 2px;
    overflow: hidden;
    background: #fff;
  }
  .map-wrap iframe {
    width: 100%;
    height: 280px;
    border: 0;
  }
  .map-address {
    padding: 16px 20px;
    font-size: 14px;
    color: var(--text-light);
    display: flex;
    align-items: center;
    gap: 8px;
  }

  /* Gallery */
  .gallery-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-top: 32px;
  }
  .gallery-item {
    position: relative;
    aspect-ratio: 3 / 4;
    border-radius: 2px;
    overflow: hidden;
    border: 2px solid rgba(201,169,110,0.25);
    background: #fff;
    transition: transform 0.3s, box-shadow 0.3s, border-color 0.3s;
    cursor: pointer;
  }
  .gallery-item:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0,0,0,0.1);
    border-color: var(--gold);
  }
  .gallery-item img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }

  /* Lightbox */
  .lightbox {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0,0,0,0.9);
    z-index: 9999;
    align-items: center;
    justify-content: center;
    cursor: pointer;
  }
  .lightbox.show { display: flex; }
  .lightbox img {
    max-width: 90vw;
    max-height: 90vh;
    object-fit: contain;
    border-radius: 2px;
    box-shadow: 0 4px 40px rgba(0,0,0,0.5);
  }
  .lightbox-close {
    position: absolute;
    top: 20px;
    right: 24px;
    color: #fff;
    font-size: 32px;
    cursor: pointer;
    opacity: 0.7;
    transition: opacity 0.3s;
    line-height: 1;
  }
  .lightbox-close:hover { opacity: 1; }

  /* Countdown */
  .countdown {
    display: flex;
    justify-content: center;
    gap: 20px;
    margin-top: 16px;
  }
  .countdown-item {
    text-align: center;
    min-width: 60px;
  }
  .countdown-num {
    font-size: 40px;
    font-weight: 300;
    color: var(--maroon);
    line-height: 1;
    font-variant-numeric: tabular-nums;
  }
  .countdown-label {
    font-size: 12px;
    letter-spacing: 2px;
    color: var(--text-light);
    margin-top: 4px;
  }

  /* RSVP */
  .rsvp-section {
    background: linear-gradient(160deg, #5c1a28, #8b2e3e);
    color: #fff;
    padding: 72px 24px;
    text-align: center;
  }
  .rsvp-section .section-title { color: var(--gold-light); }
  .rsvp-text {
    font-size: 18px;
    color: rgba(255,255,255,0.85);
    margin-bottom: 32px;
    line-height: 1.8;
  }
  .rsvp-form {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 14px;
    max-width: 360px;
    margin: 0 auto;
  }
  .rsvp-form input {
    width: 100%;
    padding: 14px 18px;
    border: 1px solid rgba(201,169,110,0.4);
    border-radius: 2px;
    background: rgba(255,255,255,0.08);
    color: #fff;
    font-size: 15px;
    font-family: inherit;
    outline: none;
    transition: border-color 0.3s;
  }
  .rsvp-form input::placeholder { color: rgba(255,255,255,0.4); }
  .rsvp-form input:focus { border-color: var(--gold); }
  .btn-rsvp {
    width: 100%;
    padding: 14px;
    border: none;
    border-radius: 2px;
    background: var(--gold);
    color: var(--maroon-deep);
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 2px;
    cursor: pointer;
    font-family: inherit;
    transition: background 0.3s, transform 0.15s;
  }
  .btn-rsvp:hover { background: var(--gold-light); }
  .btn-rsvp:active { transform: scale(0.98); }
  .rsvp-confirm {
    display: none;
    padding: 12px 20px;
    background: rgba(201,169,110,0.15);
    border: 1px solid var(--gold);
    border-radius: 2px;
    color: var(--gold-light);
    font-size: 15px;
    margin-top: 16px;
  }
  .rsvp-confirm.show { display: inline-block; }

  /* Footer */
  .footer {
    text-align: center;
    padding: 40px 24px;
    font-size: 13px;
    color: var(--text-light);
  }

  @media (max-width: 480px) {
    .hero-photo-frame { width: 100px; height: 100px; }
    .hero-card { padding: 40px 24px; }
    .hero-date { font-size: 36px; }
    .info-card { padding: 20px; }
    .countdown { gap: 12px; }
    .countdown-num { font-size: 30px; }
    .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 12px; }
  }
</style>
</head>
<body>

<!-- Hero -->
<section class="hero">
  <div class="particles" id="particles"></div>
  <div class="hero-card">
    <div class="hero-photo-frame">
      <img class="hero-photo" id="heroPhoto" src="birthday-photo.jpg" alt="生日照片" onerror="this.style.display='none';this.nextElementSibling.style.display='flex';">
      <div class="hero-photo-placeholder" style="display:none;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2">
          <path d="M20 21v-2a4 4 0 00-4-4H8a4 4 0 00-4 4v2"/>
          <circle cx="12" cy="7" r="4"/>
        </svg>
      </div>
    </div>
    <p class="hero-eyebrow">You Are Invited</p>
    <h1 class="hero-h1">生日之约</h1>
    <p class="hero-sub">BIRTHDAY CELEBRATION</p>
    <div class="hero-divider"></div>
    <p class="hero-date">6.19<span>六月十九日</span></p>
  </div>
  <div class="scroll-hint">向下翻阅</div>
</section>

<!-- Details -->
<section class="section">
  <h2 class="section-title">宴会详情</h2>
  <div class="info-grid">
    <div class="info-card">
      <div class="info-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>
        </svg>
      </div>
      <div>
        <p class="info-label">日期</p>
        <p class="info-value">2026年6月19日 星期五</p>
        <small>农历五月初四</small>
      </div>
    </div>
    <div class="info-card">
      <div class="info-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>
        </svg>
      </div>
      <div>
        <p class="info-label">时间</p>
        <p class="info-value">傍晚 18:00</p>
        <small>敬请准时赴宴</small>
      </div>
    </div>
    <div class="info-card">
      <div class="info-icon">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/>
        </svg>
      </div>
      <div>
        <p class="info-label">地点</p>
        <p class="info-value">大唐汇庆楼</p>
        <small>山西省太原市万柏林区</small>
      </div>
    </div>
  </div>
  <div class="map-wrap">
    <iframe
      src="https://map.baidu.com/search/%E5%A4%AA%E5%8E%9F%E5%A4%A7%E5%94%90%E6%B1%87%E5%BA%86%E6%A5%BC/@12522687.314194936,4576604.65515257,15z"
      allowfullscreen
      loading="lazy"
      referrerpolicy="no-referrer">
    </iframe>
    <div class="map-address">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--maroon)" stroke-width="2">
        <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/>
      </svg>
      山西省太原市万柏林区 · 大唐汇庆楼
    </div>
  </div>
</section>

<!-- Gallery -->
<section class="section" style="padding-top: 0;">
  <h2 class="section-title">照片集</h2>
  <div class="gallery-grid" id="gallery">
    <div class="gallery-item"><img src="1.jpg" alt="照片 1" loading="lazy"></div>
    <div class="gallery-item"><img src="2.jpg" alt="照片 2" loading="lazy"></div>
    <div class="gallery-item"><img src="3.jpg" alt="照片 3" loading="lazy"></div>
    <div class="gallery-item"><img src="4.jpg" alt="照片 4" loading="lazy"></div>
    <div class="gallery-item"><img src="5.jpg" alt="照片 5" loading="lazy"></div>
    <div class="gallery-item"><img src="6.jpg" alt="照片 6" loading="lazy"></div>
  </div>
</section>

<!-- Lightbox -->
<div class="lightbox" id="lightbox">
  <span class="lightbox-close">&times;</span>
  <img src="" alt="照片大图" id="lightbox-img">
</div>

<!-- Countdown -->
<section class="section" style="padding-top: 0;">
  <h2 class="section-title">距离宴会还有</h2>
  <div class="countdown" id="countdown">
    <div class="countdown-item"><div class="countdown-num" id="cd-days">--</div><div class="countdown-label">天</div></div>
    <div class="countdown-item"><div class="countdown-num" id="cd-hours">--</div><div class="countdown-label">时</div></div>
    <div class="countdown-item"><div class="countdown-num" id="cd-mins">--</div><div class="countdown-label">分</div></div>
    <div class="countdown-item"><div class="countdown-num" id="cd-secs">--</div><div class="countdown-label">秒</div></div>
  </div>
</section>

<!-- RSVP -->
<section class="rsvp-section">
  <h2 class="section-title">确认出席</h2>
  <p class="rsvp-text">诚挚期待您的到来，<br>请留下姓名以确认出席。</p>
  <div class="rsvp-form" id="rsvp-form">
    <input type="text" id="rsvp-name" placeholder="您的姓名" maxlength="20">
    <input type="text" id="rsvp-guests" placeholder="同行人数（选填）" maxlength="3">
    <button class="btn-rsvp" id="btn-rsvp">确认出席</button>
  </div>
  <div class="rsvp-confirm" id="rsvp-confirm"></div>
</section>

<!-- Footer -->
<footer class="footer">
  <p>期待与您相聚，共度美好时光。</p>
</footer>

<script>
  // Particles
  (function() {
    var container = document.getElementById('particles');
    for (var i = 0; i < 40; i++) {
      var p = document.createElement('div');
      p.className = 'particle';
      var size = Math.random() * 4 + 2;
      p.style.width = size + 'px';
      p.style.height = size + 'px';
      p.style.left = Math.random() * 100 + '%';
      p.style.top = (Math.random() * 60 + 40) + '%';
      p.style.animationDuration = (Math.random() * 6 + 4) + 's';
      p.style.animationDelay = Math.random() * 6 + 's';
      container.appendChild(p);
    }
  })();

  // Countdown
  (function() {
    var target = new Date('2026-06-19T18:00:00+08:00');
    function pad(n) { return String(n).padStart(2, '0'); }
    function tick() {
      var now = new Date();
      var diff = target - now;
      if (diff < 0) {
        document.getElementById('cd-days').textContent = '0';
        document.getElementById('cd-hours').textContent = '00';
        document.getElementById('cd-mins').textContent = '00';
        document.getElementById('cd-secs').textContent = '00';
        return;
      }
      var days = Math.floor(diff / 86400000);
      diff -= days * 86400000;
      var hrs = Math.floor(diff / 3600000);
      diff -= hrs * 3600000;
      var mins = Math.floor(diff / 60000);
      diff -= mins * 60000;
      var secs = Math.floor(diff / 1000);
      document.getElementById('cd-days').textContent = days;
      document.getElementById('cd-hours').textContent = pad(hrs);
      document.getElementById('cd-mins').textContent = pad(mins);
      document.getElementById('cd-secs').textContent = pad(secs);
    }
    tick();
    setInterval(tick, 1000);
  })();

  // RSVP
  document.getElementById('btn-rsvp').addEventListener('click', function() {
    var name = document.getElementById('rsvp-name').value.trim();
    if (!name) {
      document.getElementById('rsvp-name').style.borderColor = '#e74c3c';
      document.getElementById('rsvp-name').focus();
      return;
    }
    document.getElementById('rsvp-name').style.borderColor = '';
    var guests = document.getElementById('rsvp-guests').value.trim();
    var msg = guests
      ? name + '，感谢确认！期待您与 ' + guests + ' 位同伴的光临。'
      : name + '，感谢确认！期待您的光临。';
    document.getElementById('rsvp-confirm').textContent = msg;
    document.getElementById('rsvp-confirm').classList.add('show');
    document.getElementById('rsvp-form').style.display = 'none';
  });

  // Gallery lightbox
  (function() {
    var lightbox = document.getElementById('lightbox');
    var lightboxImg = document.getElementById('lightbox-img');
    var closeBtn = lightbox.querySelector('.lightbox-close');
    var galleryItems = document.querySelectorAll('.gallery-item img');

    galleryItems.forEach(function(img) {
      img.parentElement.addEventListener('click', function() {
        lightboxImg.src = img.src;
        lightbox.classList.add('show');
      });
    });

    function closeLightbox() {
      lightbox.classList.remove('show');
      lightboxImg.src = '';
    }

    closeBtn.addEventListener('click', function(e) {
      e.stopPropagation();
      closeLightbox();
    });

    lightbox.addEventListener('click', function(e) {
      if (e.target === lightbox) {
        closeLightbox();
      }
    });

    document.addEventListener('keydown', function(e) {
      if (e.key === 'Escape' && lightbox.classList.contains('show')) {
        closeLightbox();
      }
    });
  })();
</script>

</body>
</html>'''

pathlib.Path(r'C:\Users\27689\Documents\Codex\2026-06-08\6-19\outputs\invitation.html').write_text(html, encoding='utf-8')
print('OK')
