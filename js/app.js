// NABAAFASHION - App Interactions
document.addEventListener('DOMContentLoaded', () => {
    
    // ═══ Loader ═══
    setTimeout(() => document.getElementById('loader')?.classList.add('hidden'), 1800);
    
    // ═══ Custom Cursor ═══
    const dot = document.getElementById('cursorDot');
    const ring = document.getElementById('cursorRing');
    let mouseX = 0, mouseY = 0, ringX = 0, ringY = 0;
    
    if (dot && ring) {
        document.addEventListener('mousemove', (e) => {
            mouseX = e.clientX;
            mouseY = e.clientY;
            dot.style.left = mouseX + 'px';
            dot.style.top = mouseY + 'px';
        });
        
        const animateRing = () => {
            ringX += (mouseX - ringX) * 0.15;
            ringY += (mouseY - ringY) * 0.15;
            ring.style.left = ringX + 'px';
            ring.style.top = ringY + 'px';
            requestAnimationFrame(animateRing);
        };
        animateRing();
        
        document.querySelectorAll('a, button, .tab, .product-card').forEach(el => {
            el.addEventListener('mouseenter', () => ring.classList.add('hover'));
            el.addEventListener('mouseleave', () => ring.classList.remove('hover'));
        });
    }
    
    // ═══ Particles ═══
    const pc = document.getElementById('bgParticles');
    if (pc) {
        for (let i = 0; i < 40; i++) {
            const p = document.createElement('div');
            p.className = 'particle';
            p.style.left = Math.random() * 100 + '%';
            p.style.animationDuration = (Math.random() * 15 + 15) + 's';
            p.style.animationDelay = (Math.random() * 15) + 's';
            p.style.opacity = Math.random() * 0.5 + 0.3;
            p.style.width = p.style.height = (Math.random() * 3 + 2) + 'px';
            pc.appendChild(p);
        }
    }
    
    // ═══ Navbar scroll ═══
    const nav = document.getElementById('luxNav');
    window.addEventListener('scroll', () => {
        nav?.classList.toggle('scrolled', window.scrollY > 50);
    });
    
    // ═══ Reveal on scroll ═══
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(e => {
            if (e.isIntersecting) e.target.classList.add('visible');
        });
    }, { threshold: 0.15 });
    
    document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
    
    // ═══ Counter animation ═══
    const counters = document.querySelectorAll('.stat-num[data-count]');
    const counterObserver = new IntersectionObserver((entries) => {
        entries.forEach(e => {
            if (e.isIntersecting && !e.target.dataset.done) {
                e.target.dataset.done = '1';
                const target = +e.target.dataset.count;
                let current = 0;
                const step = target / 60;
                const interval = setInterval(() => {
                    current += step;
                    if (current >= target) {
                        current = target;
                        clearInterval(interval);
                    }
                    e.target.textContent = Math.floor(current);
                }, 16);
            }
        });
    }, { threshold: 0.5 });
    
    counters.forEach(c => counterObserver.observe(c));
    
    // ═══ Smooth scroll ═══
    document.querySelectorAll('[data-link]').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const target = link.getAttribute('href');
            if (target?.startsWith('#')) {
                document.querySelector(target)?.scrollIntoView({ behavior: 'smooth' });
                document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
                link.classList.add('active');
                closeMobileMenu();
            }
        });
    });
    
    // ═══ Contact form ═══
    document.getElementById('contactForm')?.addEventListener('submit', (e) => {
        e.preventDefault();
        showToast('✅ تم إرسال رسالتك، سنتواصل قريباً', 'success');
        e.target.reset();
    });
    
    // ═══ Close modals on backdrop ═══
    document.querySelectorAll('.lux-modal').forEach(m => {
        m.addEventListener('click', (e) => {
            if (e.target === m) m.classList.remove('active');
        });
    });
    
    // ═══ ESC to close ═══
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            document.querySelectorAll('.lux-modal.active').forEach(m => m.classList.remove('active'));
            closeMobileMenu();
        }
    });
});

function toggleMobileMenu() {
    document.getElementById('mobileMenu').classList.toggle('open');
}
function closeMobileMenu() {
    document.getElementById('mobileMenu').classList.remove('open');
}

// 3D Tilt effect on product cards
document.addEventListener('mousemove', (e) => {
    document.querySelectorAll('.product-card').forEach(card => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        if (x >= 0 && x <= rect.width && y >= 0 && y <= rect.height) {
            const rx = ((y - rect.height/2) / rect.height) * -8;
            const ry = ((x - rect.width/2) / rect.width) * 8;
            card.style.transform = `perspective(1000px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-8px)`;
        }
    });
});
