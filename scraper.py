#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌟 NABAAFASHION v2.0 - ULTRA LUXURY EDITION
Cinematic Design + Premium Animations + 3D Effects
"""

import os

# ============================================================
# ⚙️ الإعدادات
# ============================================================
SITE_NAME = "NABAAFASHION"
ADMIN_PIN = "nabaafashion"
CONTACT_EMAIL = "nabaafasion98@gmail.com"
CONTACT_PHONE = "+9710509307702"
CLOUDINARY_CLOUD_NAME = "dnmpmysk6"
CLOUDINARY_API_KEY = "gjm22x_m"
CLOUDINARY_UPLOAD_PRESET = "nabaafashion_preset"
CLOUDINARY_FOLDER = "nabaafashion"

GOLD_PRIMARY = "#D4AF37"
GOLD_LIGHT = "#F4E4C1"
GOLD_DARK = "#B8960C"
GOLD_DEEP = "#8B6914"


def create_directory_structure():
    for d in ['css', 'js', 'images', 'assets']:
        os.makedirs(d, exist_ok=True)
        print(f"✅ {d}/")


# ============================================================
# 🌐 index.html - Ultra Luxury Edition
# ============================================================
def create_index_html():
    html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{SITE_NAME} | Luxury Perfumes & Gulf Fashion</title>
    <meta name="description" content="Luxury perfumes and Gulf clothing - AED prices">
    <meta name="theme-color" content="{GOLD_PRIMARY}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;900&family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,700&family=Cormorant+Garamond:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <link rel="stylesheet" href="css/luxury.css">
    <link rel="stylesheet" href="css/animations.css">
    <link rel="stylesheet" href="css/admin.css">
</head>
<body>

    <!-- ═══════════ LOADING SCREEN ═══════════ -->
    <div id="loader" class="loader">
        <div class="loader-content">
            <div class="loader-logo">
                <i class="fas fa-gem"></i>
            </div>
            <div class="loader-text">{SITE_NAME}</div>
            <div class="loader-bar"><div class="loader-bar-fill"></div></div>
        </div>
    </div>

    <!-- ═══════════ CUSTOM CURSOR ═══════════ -->
    <div class="cursor-dot" id="cursorDot"></div>
    <div class="cursor-ring" id="cursorRing"></div>

    <!-- ═══════════ BACKGROUND LAYERS ═══════════ -->
    <div class="bg-layer">
        <div class="bg-aurora"></div>
        <div class="bg-grid"></div>
        <div class="bg-particles" id="bgParticles"></div>
    </div>

    <!-- ═══════════ NAVIGATION ═══════════ -->
    <nav class="lux-nav" id="luxNav">
        <div class="nav-inner">
            <a href="#home" class="brand">
                <div class="brand-mark">
                    <i class="fas fa-gem"></i>
                </div>
                <div class="brand-text">
                    <span class="brand-main">{SITE_NAME}</span>
                    <span class="brand-sub">LUXURY HOUSE</span>
                </div>
            </a>
            <div class="nav-menu">
                <a href="#home" class="nav-item active" data-link>الرئيسية</a>
                <a href="#collection" class="nav-item" data-link>المجموعة</a>
                <a href="#story" class="nav-item" data-link>قصتنا</a>
                <a href="#contact" class="nav-item" data-link>تواصل</a>
            </div>
            <div class="nav-actions">
                <button class="icon-btn search-trigger" onclick="openSearch()" aria-label="بحث">
                    <i class="fas fa-search"></i>
                </button>
                <button class="icon-btn cart-trigger" onclick="toggleCart()" aria-label="السلة">
                    <i class="fas fa-shopping-bag"></i>
                    <span class="cart-badge" id="cartCount">0</span>
                </button>
                <button class="menu-toggle" onclick="toggleMobileMenu()" aria-label="القائمة">
                    <span></span><span></span><span></span>
                </button>
            </div>
        </div>
    </nav>

    <!-- Mobile Menu -->
    <div class="mobile-menu" id="mobileMenu">
        <a href="#home" onclick="closeMobileMenu()">الرئيسية</a>
        <a href="#collection" onclick="closeMobileMenu()">المجموعة</a>
        <a href="#story" onclick="closeMobileMenu()">قصتنا</a>
        <a href="#contact" onclick="closeMobileMenu()">تواصل</a>
    </div>

    <!-- ═══════════ HERO ═══════════ -->
    <section id="home" class="hero">
        <div class="hero-bg-glow"></div>
        <div class="hero-content">
            <div class="hero-badge reveal">
                <span class="badge-line"></span>
                <span>المجموعة الحصرية 2026</span>
                <span class="badge-line"></span>
            </div>
            <h1 class="hero-title reveal">
                <span class="title-line">فن العطور</span>
                <span class="title-line gold-shine">& الأناقة الخليجية</span>
            </h1>
            <p class="hero-subtitle reveal">
                حيث تلتقي الحرفية الفاخرة بالتراث العربي الأصيل —<br>
                مجموعة مختارة من أرقى العطور والملابس الخليجية
            </p>
            <div class="hero-cta reveal">
                <a href="#collection" class="btn-lux btn-primary" data-link>
                    <span>اكتشف المجموعة</span>
                    <i class="fas fa-arrow-left"></i>
                </a>
                <a href="#story" class="btn-lux btn-ghost" data-link>
                    <span>قصتنا</span>
                </a>
            </div>
            <div class="hero-stats reveal">
                <div class="stat">
                    <span class="stat-num" data-count="1000">0</span>
                    <span class="stat-lbl">+ عميل</span>
                </div>
                <div class="stat-divider"></div>
                <div class="stat">
                    <span class="stat-num" data-count="500">0</span>
                    <span class="stat-lbl">+ منتج</span>
                </div>
                <div class="stat-divider"></div>
                <div class="stat">
                    <span class="stat-num" data-count="7">0</span>
                    <span class="stat-lbl">إمارات</span>
                </div>
            </div>
        </div>
        <div class="scroll-indicator">
            <span>مرر للأسفل</span>
            <div class="scroll-line"></div>
        </div>
    </section>

    <!-- ═══════════ MARQUEE ═══════════ -->
    <div class="marquee">
        <div class="marquee-track">
            <span>✦ عود كمبودي فاخر</span>
            <span>✦ مسك أبيض نقي</span>
            <span>✦ بشوت ملكية</span>
            <span>✦ عبّايات مطرزة يدوياً</span>
            <span>✦ ورد طائفي</span>
            <span>✦ كندورة إماراتية</span>
            <span>✦ عنبر أصيل</span>
            <span>✦ عود كمبودي فاخر</span>
            <span>✦ مسك أبيض نقي</span>
            <span>✦ بشوت ملكية</span>
            <span>✦ عبّايات مطرزة يدوياً</span>
            <span>✦ ورد طائفي</span>
        </div>
    </div>

    <!-- ═══════════ COLLECTION ═══════════ -->
    <section id="collection" class="collection">
        <div class="section-head reveal">
            <span class="eyebrow">المجموعة</span>
            <h2 class="section-title">قطع <em class="gold-shine">مختارة بعناية</em></h2>
            <p class="section-desc">كل قطعة تحكي قصة فخامة وذوق رفيع</p>
        </div>

        <div class="filter-tabs reveal">
            <button class="tab active" data-filter="all">الكل</button>
            <button class="tab" data-filter="oud">عود</button>
            <button class="tab" data-filter="musk">مسك</button>
            <button class="tab" data-filter="floral">زهري</button>
            <button class="tab" data-filter="oriental">شرقي</button>
            <button class="tab" data-filter="clothing">ملابس</button>
        </div>

        <div class="product-grid" id="productGrid"></div>
    </section>

    <!-- ═══════════ STORY ═══════════ -->
    <section id="story" class="story">
        <div class="story-grid">
            <div class="story-visual reveal">
                <div class="story-frame">
                    <div class="story-ornament">
                        <i class="fas fa-gem"></i>
                    </div>
                    <div class="story-label">
                        <span>EST.</span>
                        <span class="story-year">2026</span>
                        <span>DUBAI</span>
                    </div>
                </div>
            </div>
            <div class="story-text reveal">
                <span class="eyebrow">قصتنا</span>
                <h2 class="section-title">حرفة <em class="gold-shine">تتوارثها الأجيال</em></h2>
                <p class="story-p">
                    في قلب دبي، حيث تلتقي التجارة العالمية بالتراث العربي، وُلدت <strong>{SITE_NAME}</strong> — 
                    بيت فخامة يحتفي بالحرفية والذوق الرفيع.
                </p>
                <p class="story-p">
                    نختار كل عطر من أرقى المزارع، وكل قطعة قماش من أنامل الحرفيين المهرة، 
                    لنقدم لك تجربة ترتقي بكل تفصيل إلى مستوى الفن.
                </p>
                <div class="story-features">
                    <div class="feature">
                        <i class="fas fa-award"></i>
                        <span>جودة مضمونة 100%</span>
                    </div>
                    <div class="feature">
                        <i class="fas fa-truck-fast"></i>
                        <span>توصيل خلال 24 ساعة</span>
                    </div>
                    <div class="feature">
                        <i class="fas fa-gift"></i>
                        <span>تغليف فاخر مجاني</span>
                    </div>
                    <div class="feature">
                        <i class="fas fa-headset"></i>
                        <span>خدمة عملاء VIP</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ═══════════ CONTACT ═══════════ -->
    <section id="contact" class="contact">
        <div class="section-head reveal">
            <span class="eyebrow">تواصل</span>
            <h2 class="section-title">نحن هنا <em class="gold-shine">لخدمتك</em></h2>
        </div>
        <div class="contact-wrap reveal">
            <div class="contact-info">
                <div class="info-item">
                    <div class="info-icon"><i class="fas fa-envelope"></i></div>
                    <div>
                        <span class="info-label">البريد الإلكتروني</span>
                        <a href="mailto:{CONTACT_EMAIL}" class="info-value">{CONTACT_EMAIL}</a>
                    </div>
                </div>
                <div class="info-item">
                    <div class="info-icon"><i class="fas fa-phone"></i></div>
                    <div>
                        <span class="info-label">الهاتف</span>
                        <a href="tel:{CONTACT_PHONE}" class="info-value" dir="ltr">{CONTACT_PHONE}</a>
                    </div>
                </div>
                <div class="info-item">
                    <div class="info-icon"><i class="fas fa-location-dot"></i></div>
                    <div>
                        <span class="info-label">الموقع</span>
                        <span class="info-value">دبي، الإمارات العربية المتحدة</span>
                    </div>
                </div>
                <div class="social-row">
                    <a href="https://wa.me/{CONTACT_PHONE.replace('+', '')}" target="_blank" class="social-btn">
                        <i class="fab fa-whatsapp"></i>
                    </a>
                    <a href="#" class="social-btn"><i class="fab fa-instagram"></i></a>
                    <a href="#" class="social-btn"><i class="fab fa-tiktok"></i></a>
                    <a href="#" class="social-btn"><i class="fab fa-x-twitter"></i></a>
                </div>
            </div>
            <form class="contact-form" id="contactForm">
                <div class="field">
                    <input type="text" placeholder="الاسم الكامل" required>
                </div>
                <div class="field">
                    <input type="email" placeholder="البريد الإلكتروني" required>
                </div>
                <div class="field">
                    <textarea placeholder="رسالتك..." rows="5" required></textarea>
                </div>
                <button type="submit" class="btn-lux btn-primary full">
                    <span>أرسل الرسالة</span>
                    <i class="fas fa-paper-plane"></i>
                </button>
            </form>
        </div>
    </section>

    <!-- ═══════════ FOOTER ═══════════ -->
    <footer class="lux-footer">
        <div class="footer-inner">
            <div class="footer-brand">
                <div class="brand-mark lg"><i class="fas fa-gem"></i></div>
                <h3>{SITE_NAME}</h3>
                <p>Luxury Perfumes & Gulf Fashion</p>
            </div>
            <div class="footer-links">
                <h4>الموقع</h4>
                <a href="#home" data-link>الرئيسية</a>
                <a href="#collection" data-link>المجموعة</a>
                <a href="#story" data-link>قصتنا</a>
                <a href="#contact" data-link>تواصل</a>
            </div>
            <div class="footer-links">
                <h4>سياسات</h4>
                <a href="#">الشحن والتوصيل</a>
                <a href="#">الإرجاع والاستبدال</a>
                <a href="#">الخصوصية</a>
                <a href="#">الشروط</a>
            </div>
            <div class="footer-contact">
                <h4>تواصل</h4>
                <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
                <a href="tel:{CONTACT_PHONE}" dir="ltr">{CONTACT_PHONE}</a>
                <p>دبي، الإمارات</p>
            </div>
        </div>
        <div class="footer-bottom">
            <span>© 2026 {SITE_NAME}. جميع الحقوق محفوظة.</span>
            <span>صُنع بـ <i class="fas fa-heart gold"></i> في دبي</span>
        </div>
    </footer>

    <!-- ═══════════ ADMIN ═══════════ -->
    <button class="admin-trigger" onclick="showAdminLock()" aria-label="لوحة التحكم">
        <i class="fas fa-lock"></i>
    </button>

    <div id="adminLockModal" class="lux-modal">
        <div class="modal-card">
            <button class="modal-close" onclick="closeAdminLock()"><i class="fas fa-times"></i></button>
            <div class="modal-icon"><i class="fas fa-shield-halved"></i></div>
            <h3>لوحة التحكم</h3>
            <p>أدخل رمز الدخول</p>
            <input type="password" id="adminPasswordInput" class="lux-input" placeholder="رمز الدخول">
            <div id="pinError" class="error-msg"></div>
            <button class="btn-lux btn-primary full" onclick="verifyPin()">دخول</button>
        </div>
    </div>

    <div id="adminPanel" class="admin-panel">
        <div class="panel-head">
            <h2><i class="fas fa-gem"></i> إدارة المنتجات</h2>
            <button class="close-panel" onclick="closeAdminPanel()"><i class="fas fa-times"></i></button>
        </div>
        <form id="productForm" class="panel-body">
            <div class="panel-section">
                <h3>صورة المنتج</h3>
                <div class="upload-glass" id="uploadArea">
                    <input type="file" id="imageUpload" accept="image/*" hidden onchange="handleImageUpload(event)">
                    <i class="fas fa-cloud-arrow-up upload-icon"></i>
                    <p>اسحب الصورة هنا أو اضغط</p>
                    <button type="button" class="btn-lux btn-ghost sm" onclick="document.getElementById('imageUpload').click()">
                        اختر صورة
                    </button>
                </div>
                <div id="uploadProgress" class="upload-progress"></div>
                <div id="imagePreview" class="img-preview"></div>
                <input type="hidden" id="productImage" required>
            </div>
            <div class="panel-section">
                <h3>التفاصيل</h3>
                <input type="text" id="productName" class="lux-input" placeholder="اسم المنتج" required>
                <input type="number" id="productPrice" class="lux-input" placeholder="السعر (درهم)" required>
                <select id="productCategory" class="lux-input" required>
                    <option value="">اختر التصنيف</option>
                    <option value="oud">عود</option>
                    <option value="musk">مسك</option>
                    <option value="floral">زهري</option>
                    <option value="oriental">شرقي</option>
                    <option value="clothing">ملابس</option>
                </select>
                <textarea id="productDescription" class="lux-input" rows="4" placeholder="الوصف" required></textarea>
            </div>
            <div class="panel-actions">
                <button type="submit" class="btn-lux btn-primary"><i class="fas fa-plus"></i> إضافة</button>
                <button type="button" class="btn-lux btn-ghost" onclick="resetAdminForm()">مسح</button>
            </div>
        </form>
    </div>

    <!-- ═══════════ CART ═══════════ -->
    <div id="cartModal" class="lux-modal">
        <div class="modal-card cart-modal-card">
            <button class="modal-close" onclick="toggleCart()"><i class="fas fa-times"></i></button>
            <h3><i class="fas fa-shopping-bag"></i> سلة التسوق</h3>
            <div id="cartItems" class="cart-items"></div>
            <div class="cart-total-row">
                <span>المجموع:</span>
                <span id="cartTotal" class="gold-shine">0 درهم</span>
            </div>
            <button class="btn-lux btn-primary full" onclick="checkout()">
                <i class="fas fa-credit-card"></i> إتمام الشراء
            </button>
        </div>
    </div>

    <!-- ═══════════ SEARCH ═══════════ -->
    <div id="searchModal" class="lux-modal">
        <div class="modal-card search-modal-card">
            <button class="modal-close" onclick="closeSearch()"><i class="fas fa-times"></i></button>
            <h3>البحث</h3>
            <input type="text" id="searchInput" class="lux-input" placeholder="ابحث عن منتج..." oninput="performSearch(this.value)">
            <div id="searchResults" class="search-results"></div>
        </div>
    </div>

    <!-- ═══════════ TOAST ═══════════ -->
    <div id="toastContainer" class="toast-container"></div>

    <script>
        window.NABAA_CONFIG = {{
            cloudName: "{CLOUDINARY_CLOUD_NAME}",
            apiKey: "{CLOUDINARY_API_KEY}",
            uploadPreset: "{CLOUDINARY_UPLOAD_PRESET}",
            folder: "{CLOUDINARY_FOLDER}",
            adminPin: "{ADMIN_PIN}",
            adminEmail: "{CONTACT_EMAIL}"
        }};
    </script>
    <script src="js/products.js"></script>
    <script src="js/admin.js"></script>
    <script src="js/app.js"></script>
</body>
</html>'''
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("✅ index.html")


# ============================================================
# 💎 css/luxury.css - التصميم الفاخر الرئيسي
# ============================================================
def create_luxury_css():
    css = f'''/* ============================================
   NABAAFASHION v2.0 - ULTRA LUXURY
   ============================================ */

:root {{
    --gold: {GOLD_PRIMARY};
    --gold-light: {GOLD_LIGHT};
    --gold-dark: {GOLD_DARK};
    --gold-deep: {GOLD_DEEP};
    --gold-gradient: linear-gradient(135deg, {GOLD_DARK} 0%, {GOLD_PRIMARY} 50%, {GOLD_LIGHT} 100%);
    --gold-shine: linear-gradient(135deg, {GOLD_LIGHT} 0%, {GOLD_PRIMARY} 40%, {GOLD_DARK} 70%, {GOLD_PRIMARY} 100%);
    
    --bg: #050505;
    --bg-elev: #0a0a0a;
    --surface: rgba(255, 255, 255, 0.03);
    --border: rgba(212, 175, 55, 0.15);
    --border-hover: rgba(212, 175, 55, 0.4);
    
    --text: #ffffff;
    --text-muted: rgba(255, 255, 255, 0.65);
    --text-dim: rgba(255, 255, 255, 0.4);
    
    --ff-display: 'Playfair Display', serif;
    --ff-body: 'Cairo', sans-serif;
    --ff-serif: 'Cormorant Garamond', serif;
}}

* {{ margin: 0; padding: 0; box-sizing: border-box; }}

html {{ scroll-behavior: smooth; }}

body {{
    font-family: var(--ff-body);
    background: var(--bg);
    color: var(--text);
    overflow-x: hidden;
    min-height: 100vh;
    line-height: 1.6;
    cursor: none;
}}

a {{ color: inherit; text-decoration: none; }}
button {{ font-family: inherit; cursor: none; border: none; background: none; }}
img {{ max-width: 100%; display: block; }}

/* ═══════════ LOADER ═══════════ */
.loader {{
    position: fixed;
    inset: 0;
    background: var(--bg);
    z-index: 99999;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: opacity 0.8s, visibility 0.8s;
}}

.loader.hidden {{ opacity: 0; visibility: hidden; }}

.loader-content {{ text-align: center; }}

.loader-logo {{
    font-size: 4rem;
    color: var(--gold);
    animation: loaderPulse 1.5s ease-in-out infinite;
    margin-bottom: 1.5rem;
}}

@keyframes loaderPulse {{
    0%, 100% {{ transform: scale(1); filter: drop-shadow(0 0 20px var(--gold)); }}
    50% {{ transform: scale(1.15); filter: drop-shadow(0 0 40px var(--gold)); }}
}}

.loader-text {{
    font-family: var(--ff-display);
    font-size: 1.8rem;
    letter-spacing: 6px;
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 2s linear infinite;
    margin-bottom: 2rem;
}}

@keyframes shimmer {{
    to {{ background-position: 200% center; }}
}}

.loader-bar {{
    width: 200px;
    height: 2px;
    background: rgba(212, 175, 55, 0.15);
    border-radius: 2px;
    overflow: hidden;
    margin: 0 auto;
}}

.loader-bar-fill {{
    height: 100%;
    width: 0%;
    background: var(--gold-gradient);
    animation: loadBar 1.8s ease-in-out forwards;
}}

@keyframes loadBar {{
    to {{ width: 100%; }}
}}

/* ═══════════ CUSTOM CURSOR ═══════════ */
.cursor-dot {{
    position: fixed;
    width: 6px;
    height: 6px;
    background: var(--gold);
    border-radius: 50%;
    pointer-events: none;
    z-index: 99998;
    transform: translate(-50%, -50%);
    box-shadow: 0 0 10px var(--gold);
    transition: width 0.2s, height 0.2s;
}}

.cursor-ring {{
    position: fixed;
    width: 36px;
    height: 36px;
    border: 1.5px solid var(--gold);
    border-radius: 50%;
    pointer-events: none;
    z-index: 99997;
    transform: translate(-50%, -50%);
    transition: width 0.3s, height 0.3s, background 0.3s, border-color 0.3s;
    opacity: 0.6;
}}

.cursor-ring.hover {{
    width: 60px;
    height: 60px;
    background: rgba(212, 175, 55, 0.1);
    border-color: var(--gold-light);
}}

@media (max-width: 1024px) {{
    body, button, a {{ cursor: auto; }}
    .cursor-dot, .cursor-ring {{ display: none; }}
}}

/* ═══════════ BACKGROUND LAYERS ═══════════ */
.bg-layer {{
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
}}

.bg-aurora {{
    position: absolute;
    inset: -50%;
    background: radial-gradient(circle at 20% 20%, rgba(212, 175, 55, 0.12), transparent 40%),
                radial-gradient(circle at 80% 60%, rgba(139, 105, 20, 0.15), transparent 45%),
                radial-gradient(circle at 50% 90%, rgba(212, 175, 55, 0.08), transparent 50%);
    animation: auroraMove 25s ease-in-out infinite;
    filter: blur(60px);
}}

@keyframes auroraMove {{
    0%, 100% {{ transform: translate(0, 0) scale(1); }}
    33% {{ transform: translate(5%, -5%) scale(1.1); }}
    66% {{ transform: translate(-5%, 5%) scale(0.95); }}
}}

.bg-grid {{
    position: absolute;
    inset: 0;
    background-image: linear-gradient(rgba(212, 175, 55, 0.03) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(212, 175, 55, 0.03) 1px, transparent 1px);
    background-size: 60px 60px;
    mask-image: radial-gradient(ellipse at center, black 30%, transparent 75%);
    -webkit-mask-image: radial-gradient(ellipse at center, black 30%, transparent 75%);
}}

.bg-particles {{
    position: absolute;
    inset: 0;
}}

.particle {{
    position: absolute;
    width: 3px;
    height: 3px;
    background: var(--gold);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--gold);
    animation: floatParticle linear infinite;
}}

@keyframes floatParticle {{
    0% {{ transform: translateY(100vh) scale(0); opacity: 0; }}
    10% {{ opacity: 0.8; }}
    90% {{ opacity: 0.3; }}
    100% {{ transform: translateY(-100vh) scale(1.2); opacity: 0; }}
}}

/* ═══════════ NAVIGATION ═══════════ */
.lux-nav {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 1000;
    padding: 1.5rem 3rem;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}}

.lux-nav.scrolled {{
    padding: 1rem 3rem;
    background: rgba(5, 5, 5, 0.85);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid var(--border);
}}

.nav-inner {{
    max-width: 1400px;
    margin: 0 auto;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 2rem;
}}

.brand {{
    display: flex;
    align-items: center;
    gap: 0.9rem;
}}

.brand-mark {{
    width: 46px;
    height: 46px;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #000;
    font-size: 1.2rem;
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.5);
    animation: brandGlow 3s ease-in-out infinite;
}}

.brand-mark.lg {{
    width: 60px;
    height: 60px;
    font-size: 1.5rem;
    margin: 0 auto 1rem;
}}

@keyframes brandGlow {{
    0%, 100% {{ box-shadow: 0 0 20px rgba(212, 175, 55, 0.4); }}
    50% {{ box-shadow: 0 0 40px rgba(212, 175, 55, 0.8); }}
}}

.brand-text {{ display: flex; flex-direction: column; }}

.brand-main {{
    font-family: var(--ff-display);
    font-size: 1.3rem;
    font-weight: 900;
    letter-spacing: 2px;
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 4s linear infinite;
}}

.brand-sub {{
    font-size: 0.65rem;
    letter-spacing: 4px;
    color: var(--text-dim);
    margin-top: 2px;
}}

.nav-menu {{
    display: flex;
    gap: 2.5rem;
}}

.nav-item {{
    color: var(--text-muted);
    font-weight: 600;
    font-size: 0.95rem;
    position: relative;
    transition: color 0.3s;
    padding: 0.5rem 0;
}}

.nav-item::after {{
    content: '';
    position: absolute;
    bottom: 0;
    right: 0;
    width: 0;
    height: 1.5px;
    background: var(--gold-gradient);
    transition: width 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}}

.nav-item:hover, .nav-item.active {{
    color: var(--gold);
}}

.nav-item:hover::after, .nav-item.active::after {{
    width: 100%;
}}

.nav-actions {{
    display: flex;
    align-items: center;
    gap: 0.8rem;
}}

.icon-btn {{
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    transition: all 0.3s;
    position: relative;
}}

.icon-btn:hover {{
    background: rgba(212, 175, 55, 0.15);
    border-color: var(--border-hover);
    color: var(--gold);
    transform: translateY(-2px);
}}

.cart-badge {{
    position: absolute;
    top: -4px;
    right: -4px;
    min-width: 20px;
    height: 20px;
    padding: 0 5px;
    background: var(--gold-gradient);
    color: #000;
    border-radius: 10px;
    font-size: 0.7rem;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 0 12px rgba(212, 175, 55, 0.6);
}}

.menu-toggle {{
    display: none;
    flex-direction: column;
    gap: 5px;
    width: 44px;
    height: 44px;
    align-items: center;
    justify-content: center;
}}

.menu-toggle span {{
    width: 22px;
    height: 2px;
    background: var(--gold);
    border-radius: 2px;
    transition: all 0.3s;
}}

/* Mobile Menu */
.mobile-menu {{
    position: fixed;
    top: 0;
    right: -100%;
    width: 100%;
    max-width: 320px;
    height: 100vh;
    background: rgba(5, 5, 5, 0.98);
    backdrop-filter: blur(30px);
    z-index: 999;
    padding: 6rem 2rem 2rem;
    transition: right 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    border-left: 1px solid var(--border);
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}}

.mobile-menu.open {{ right: 0; }}

.mobile-menu a {{
    color: var(--text);
    font-size: 1.2rem;
    font-weight: 600;
    padding: 1rem 0;
    border-bottom: 1px solid var(--border);
    transition: color 0.3s;
}}

.mobile-menu a:hover {{ color: var(--gold); }}

/* ═══════════ HERO ═══════════ */
.hero {{
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 8rem 2rem 4rem;
    position: relative;
    text-align: center;
    overflow: hidden;
}}

.hero-bg-glow {{
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 800px;
    height: 800px;
    background: radial-gradient(circle, rgba(212, 175, 55, 0.15), transparent 60%);
    filter: blur(80px);
    animation: heroGlow 6s ease-in-out infinite;
    z-index: -1;
}}

@keyframes heroGlow {{
    0%, 100% {{ transform: translate(-50%, -50%) scale(1); opacity: 0.8; }}
    50% {{ transform: translate(-50%, -50%) scale(1.2); opacity: 1; }}
}}

.hero-content {{
    max-width: 900px;
    position: relative;
    z-index: 1;
}}

.hero-badge {{
    display: inline-flex;
    align-items: center;
    gap: 1rem;
    color: var(--gold);
    font-size: 0.85rem;
    font-weight: 600;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 2rem;
}}

.badge-line {{
    width: 40px;
    height: 1px;
    background: var(--gold-gradient);
}}

.hero-title {{
    font-family: var(--ff-display);
    font-size: clamp(2.5rem, 6vw, 5rem);
    font-weight: 900;
    line-height: 1.15;
    margin-bottom: 2rem;
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
}}

.title-line {{
    display: block;
}}

.gold-shine {{
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 3s linear infinite;
    font-style: italic;
}}

.hero-subtitle {{
    color: var(--text-muted);
    font-size: clamp(1rem, 1.5vw, 1.15rem);
    line-height: 1.9;
    margin-bottom: 3rem;
    max-width: 650px;
    margin-inline: auto;
}}

.hero-cta {{
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
    margin-bottom: 4rem;
}}

.btn-lux {{
    padding: 1rem 2.2rem;
    border-radius: 50px;
    font-weight: 700;
    font-size: 0.95rem;
    display: inline-flex;
    align-items: center;
    gap: 0.7rem;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
    letter-spacing: 0.5px;
}}

.btn-primary {{
    background: var(--gold-gradient);
    color: #000;
    box-shadow: 0 10px 40px rgba(212, 175, 55, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.3);
}}

.btn-primary::before {{
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(120deg, transparent 30%, rgba(255, 255, 255, 0.5) 50%, transparent 70%);
    transform: translateX(-100%);
    transition: transform 0.6s;
}}

.btn-primary:hover::before {{
    transform: translateX(100%);
}}

.btn-primary:hover {{
    transform: translateY(-3px);
    box-shadow: 0 15px 50px rgba(212, 175, 55, 0.5);
}}

.btn-ghost {{
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border-hover);
}}

.btn-ghost:hover {{
    background: rgba(212, 175, 55, 0.1);
    border-color: var(--gold);
    color: var(--gold);
    transform: translateY(-3px);
}}

.btn-lux.full {{ width: 100%; justify-content: center; }}
.btn-lux.sm {{ padding: 0.6rem 1.2rem; font-size: 0.85rem; }}

.hero-stats {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 2.5rem;
    padding: 1.5rem 2.5rem;
    background: var(--surface);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 20px;
    max-width: 500px;
    margin: 0 auto;
}}

.stat {{ text-align: center; }}

.stat-num {{
    font-family: var(--ff-display);
    font-size: 2rem;
    font-weight: 900;
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    display: block;
}}

.stat-lbl {{
    font-size: 0.8rem;
    color: var(--text-muted);
    letter-spacing: 1px;
}}

.stat-divider {{
    width: 1px;
    height: 40px;
    background: var(--border);
}}

.scroll-indicator {{
    position: absolute;
    bottom: 2rem;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
    color: var(--text-dim);
    font-size: 0.75rem;
    letter-spacing: 2px;
}}

.scroll-line {{
    width: 1px;
    height: 40px;
    background: linear-gradient(to bottom, var(--gold), transparent);
    animation: scrollAnim 2s ease-in-out infinite;
}}

@keyframes scrollAnim {{
    0%, 100% {{ transform: scaleY(0.3); transform-origin: top; opacity: 0.3; }}
    50% {{ transform: scaleY(1); opacity: 1; }}
}}

/* ═══════════ MARQUEE ═══════════ */
.marquee {{
    padding: 2rem 0;
    background: linear-gradient(90deg, transparent, rgba(212, 175, 55, 0.05), transparent);
    border-block: 1px solid var(--border);
    overflow: hidden;
    position: relative;
}}

.marquee-track {{
    display: flex;
    gap: 3rem;
    animation: marqueeScroll 40s linear infinite;
    white-space: nowrap;
    width: max-content;
}}

.marquee-track span {{
    color: var(--gold);
    font-family: var(--ff-serif);
    font-size: 1.3rem;
    font-weight: 500;
    letter-spacing: 2px;
}}

@keyframes marqueeScroll {{
    to {{ transform: translateX(-50%); }}
}}

/* ═══════════ SECTIONS ═══════════ */
.collection, .story, .contact {{
    padding: 8rem 2rem;
    max-width: 1400px;
    margin: 0 auto;
    position: relative;
}}

.section-head {{
    text-align: center;
    margin-bottom: 5rem;
}}

.eyebrow {{
    display: inline-block;
    font-size: 0.75rem;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: var(--gold);
    padding: 0.4rem 1.2rem;
    border: 1px solid var(--border-hover);
    border-radius: 50px;
    margin-bottom: 1.5rem;
    background: rgba(212, 175, 55, 0.05);
}}

.section-title {{
    font-family: var(--ff-display);
    font-size: clamp(2rem, 4.5vw, 3.5rem);
    font-weight: 900;
    margin-bottom: 1.2rem;
    line-height: 1.2;
}}

.section-desc {{
    color: var(--text-muted);
    font-size: 1.05rem;
    max-width: 600px;
    margin: 0 auto;
}}

/* ═══════════ FILTER TABS ═══════════ */
.filter-tabs {{
    display: flex;
    justify-content: center;
    gap: 0.6rem;
    margin-bottom: 4rem;
    flex-wrap: wrap;
}}

.tab {{
    padding: 0.7rem 1.6rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 50px;
    color: var(--text-muted);
    font-weight: 600;
    font-size: 0.9rem;
    transition: all 0.3s;
    backdrop-filter: blur(10px);
}}

.tab:hover {{
    color: var(--gold);
    border-color: var(--border-hover);
}}

.tab.active {{
    background: var(--gold-gradient);
    color: #000;
    border-color: transparent;
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.35);
}}

/* ═══════════ PRODUCT GRID ═══════════ */
.product-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 2rem;
}}

.product-card {{
    background: var(--surface);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 24px;
    overflow: hidden;
    position: relative;
    transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    transform-style: preserve-3d;
}}

.product-card:hover {{
    border-color: var(--border-hover);
    transform: translateY(-8px);
    box-shadow: 0 25px 60px rgba(0, 0, 0, 0.4), 0 0 60px rgba(212, 175, 55, 0.15);
}}

.product-badge {{
    position: absolute;
    top: 1rem;
    right: 1rem;
    padding: 0.4rem 1rem;
    background: var(--gold-gradient);
    color: #000;
    border-radius: 50px;
    font-size: 0.7rem;
    font-weight: 800;
    letter-spacing: 1px;
    z-index: 2;
    box-shadow: 0 4px 20px rgba(212, 175, 55, 0.5);
}}

.product-img-wrap {{
    position: relative;
    overflow: hidden;
    height: 340px;
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.05), rgba(0, 0, 0, 0.3));
}}

.product-img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}}

.product-card:hover .product-img {{
    transform: scale(1.08);
}}

.product-info {{
    padding: 1.8rem 1.5rem;
}}

.product-cat {{
    font-size: 0.7rem;
    color: var(--gold);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}}

.product-name {{
    font-family: var(--ff-display);
    font-size: 1.3rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
    color: var(--text);
}}

.product-desc {{
    color: var(--text-muted);
    font-size: 0.85rem;
    line-height: 1.6;
    margin-bottom: 1.2rem;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}}

.product-foot {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}}

.product-price {{
    font-family: var(--ff-display);
    font-size: 1.6rem;
    font-weight: 900;
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shimmer 3s linear infinite;
}}

.product-price small {{
    font-size: 0.7rem;
    font-weight: 500;
    color: var(--text-muted);
    -webkit-text-fill-color: var(--text-muted);
    margin-right: 0.3rem;
}}

.add-btn {{
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: var(--gold-gradient);
    color: #000;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    transition: all 0.3s;
    box-shadow: 0 6px 20px rgba(212, 175, 55, 0.4);
}}

.add-btn:hover {{
    transform: scale(1.1) rotate(90deg);
    box-shadow: 0 8px 30px rgba(212, 175, 55, 0.6);
}}

/* ═══════════ STORY ═══════════ */
.story {{
    background: linear-gradient(180deg, transparent, rgba(212, 175, 55, 0.03), transparent);
}}

.story-grid {{
    display: grid;
    grid-template-columns: 1fr 1.2fr;
    gap: 5rem;
    align-items: center;
}}

.story-frame {{
    aspect-ratio: 1;
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.08), rgba(0, 0, 0, 0.4));
    border: 1px solid var(--border-hover);
    border-radius: 30px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    position: relative;
    overflow: hidden;
    box-shadow: inset 0 0 80px rgba(212, 175, 55, 0.1);
}}

.story-frame::before {{
    content: '';
    position: absolute;
    inset: 20px;
    border: 1px solid var(--border);
    border-radius: 20px;
}}

.story-ornament {{
    font-size: 5rem;
    color: var(--gold);
    filter: drop-shadow(0 0 30px rgba(212, 175, 55, 0.6));
    animation: storyFloat 4s ease-in-out infinite;
    margin-bottom: 2rem;
}}

@keyframes storyFloat {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-15px); }}
}}

.story-label {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 0.5rem;
    color: var(--gold-light);
    letter-spacing: 4px;
    font-size: 0.75rem;
}}

.story-year {{
    font-family: var(--ff-display);
    font-size: 2rem;
    color: var(--gold);
    letter-spacing: 2px;
}}

.story-p {{
    color: var(--text-muted);
    font-size: 1rem;
    line-height: 1.9;
    margin-bottom: 1.2rem;
}}

.story-p strong {{ color: var(--gold); }}

.story-features {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-top: 2rem;
}}

.feature {{
    display: flex;
    align-items: center;
    gap: 0.8rem;
    padding: 1rem 1.2rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    transition: all 0.3s;
}}

.feature:hover {{
    border-color: var(--border-hover);
    transform: translateX(-4px);
}}

.feature i {{
    color: var(--gold);
    font-size: 1.2rem;
}}

.feature span {{
    font-size: 0.85rem;
    color: var(--text);
}}

/* ═══════════ CONTACT ═══════════ */
.contact-wrap {{
    display: grid;
    grid-template-columns: 1fr 1.2fr;
    gap: 3rem;
    max-width: 1100px;
    margin: 0 auto;
}}

.contact-info {{
    display: flex;
    flex-direction: column;
    gap: 1.5rem;
}}

.info-item {{
    display: flex;
    gap: 1rem;
    align-items: center;
    padding: 1.2rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    transition: all 0.3s;
}}

.info-item:hover {{
    border-color: var(--border-hover);
    transform: translateX(-4px);
}}

.info-icon {{
    width: 50px;
    height: 50px;
    border-radius: 12px;
    background: var(--gold-gradient);
    color: #000;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.2rem;
    flex-shrink: 0;
}}

.info-label {{
    display: block;
    font-size: 0.75rem;
    color: var(--text-dim);
    letter-spacing: 1px;
    margin-bottom: 0.2rem;
}}

.info-value {{
    color: var(--text);
    font-weight: 600;
    transition: color 0.3s;
}}

.info-value:hover {{ color: var(--gold); }}

.social-row {{
    display: flex;
    gap: 0.7rem;
    margin-top: 1rem;
}}

.social-btn {{
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: var(--surface);
    border: 1px solid var(--border);
    color: var(--text-muted);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    transition: all 0.3s;
}}

.social-btn:hover {{
    background: var(--gold-gradient);
    color: #000;
    border-color: transparent;
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.4);
}}

.contact-form {{
    background: var(--surface);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 2.5rem;
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
}}

.field input, .field textarea {{
    width: 100%;
    padding: 1rem 1.2rem;
    background: rgba(0, 0, 0, 0.3);
    border: 1px solid var(--border);
    border-radius: 12px;
    color: var(--text);
    font-family: var(--ff-body);
    font-size: 0.95rem;
    transition: all 0.3s;
    resize: vertical;
}}

.field input:focus, .field textarea:focus {{
    outline: none;
    border-color: var(--gold);
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.15);
}}

/* ═══════════ FOOTER ═══════════ */
.lux-footer {{
    background: linear-gradient(180deg, transparent, rgba(212, 175, 55, 0.03));
    border-top: 1px solid var(--border);
    padding: 5rem 2rem 2rem;
}}

.footer-inner {{
    max-width: 1400px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr 1fr;
    gap: 3rem;
}}

.footer-brand {{
    text-align: center;
}}

.footer-brand h3 {{
    font-family: var(--ff-display);
    font-size: 1.5rem;
    background: var(--gold-shine);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 2px;
    margin-bottom: 0.5rem;
}}

.footer-brand p {{
    color: var(--text-dim);
    font-size: 0.85rem;
    letter-spacing: 1px;
}}

.footer-links h4, .footer-contact h4 {{
    color: var(--gold);
    font-size: 0.85rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1.2rem;
}}

.footer-links a, .footer-contact a {{
    display: block;
    color: var(--text-muted);
    font-size: 0.9rem;
    padding: 0.3rem 0;
    transition: all 0.3s;
}}

.footer-links a:hover, .footer-contact a:hover {{
    color: var(--gold);
    padding-right: 5px;
}}

.footer-contact p {{
    color: var(--text-muted);
    font-size: 0.9rem;
    padding: 0.3rem 0;
}}

.footer-bottom {{
    max-width: 1400px;
    margin: 3rem auto 0;
    padding-top: 2rem;
    border-top: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: var(--text-dim);
    font-size: 0.85rem;
    flex-wrap: wrap;
    gap: 1rem;
}}

.footer-bottom i.gold {{ color: var(--gold); }}

/* ═══════════ RESPONSIVE ═══════════ */
@media (max-width: 1024px) {{
    .nav-menu {{ display: none; }}
    .menu-toggle {{ display: flex; }}
    .lux-nav {{ padding: 1rem 1.5rem; }}
    .story-grid, .contact-wrap {{ grid-template-columns: 1fr; gap: 3rem; }}
    .footer-inner {{ grid-template-columns: 1fr 1fr; }}
}}

@media (max-width: 640px) {{
    .hero {{ padding: 6rem 1.2rem 3rem; }}
    .hero-stats {{ flex-direction: column; gap: 1.2rem; padding: 1.5rem; }}
    .stat-divider {{ width: 40px; height: 1px; }}
    .collection, .story, .contact {{ padding: 5rem 1.2rem; }}
    .product-grid {{ grid-template-columns: 1fr; }}
    .footer-inner {{ grid-template-columns: 1fr; text-align: center; }}
    .footer-bottom {{ flex-direction: column; text-align: center; }}
    .story-features {{ grid-template-columns: 1fr; }}
    .contact-form {{ padding: 1.5rem; }}
    .brand-sub {{ display: none; }}
}}
'''
    
    with open('css/luxury.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ css/luxury.css")


# ============================================================
# ✨ css/animations.css
# ============================================================
def create_animations_css():
    css = '''/* Reveal Animations */
.reveal {
    opacity: 0;
    transform: translateY(40px);
    transition: opacity 0.9s cubic-bezier(0.4, 0, 0.2, 1),
                transform 0.9s cubic-bezier(0.4, 0, 0.2, 1);
}

.reveal.visible {
    opacity: 1;
    transform: translateY(0);
}

.reveal:nth-child(1) { transition-delay: 0.1s; }
.reveal:nth-child(2) { transition-delay: 0.2s; }
.reveal:nth-child(3) { transition-delay: 0.3s; }
.reveal:nth-child(4) { transition-delay: 0.4s; }
.reveal:nth-child(5) { transition-delay: 0.5s; }

/* Product Card Entrance */
.product-card {
    opacity: 0;
    transform: translateY(30px) scale(0.98);
    animation: cardIn 0.7s cubic-bezier(0.4, 0, 0.2, 1) forwards;
}

@keyframes cardIn {
    to { opacity: 1; transform: translateY(0) scale(1); }
}

.product-card:nth-child(1) { animation-delay: 0.05s; }
.product-card:nth-child(2) { animation-delay: 0.1s; }
.product-card:nth-child(3) { animation-delay: 0.15s; }
.product-card:nth-child(4) { animation-delay: 0.2s; }
.product-card:nth-child(5) { animation-delay: 0.25s; }
.product-card:nth-child(6) { animation-delay: 0.3s; }
.product-card:nth-child(7) { animation-delay: 0.35s; }
.product-card:nth-child(8) { animation-delay: 0.4s; }
'''
    
    with open('css/animations.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ css/animations.css")


# ============================================================
# 🔐 css/admin.css
# ============================================================
def create_admin_css():
    css = '''/* Admin Panel */
.admin-trigger {
    position: fixed;
    bottom: 30px;
    left: 30px;
    width: 60px;
    height: 60px;
    border-radius: 50%;
    background: rgba(5, 5, 5, 0.9);
    backdrop-filter: blur(20px);
    border: 2px solid rgba(212, 175, 55, 0.4);
    color: var(--gold);
    font-size: 1.4rem;
    cursor: pointer;
    z-index: 999;
    transition: all 0.3s;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), 0 0 20px rgba(212, 175, 55, 0.3);
}

.admin-trigger:hover {
    transform: scale(1.1) rotate(10deg);
    border-color: var(--gold);
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.6);
}

.lux-modal {
    display: none;
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(15px);
    z-index: 2000;
    align-items: center;
    justify-content: center;
    padding: 1rem;
}

.lux-modal.active { display: flex; }

.modal-card {
    background: rgba(10, 10, 10, 0.95);
    backdrop-filter: blur(30px);
    border: 1px solid var(--border-hover);
    border-radius: 24px;
    padding: 2.5rem;
    max-width: 420px;
    width: 100%;
    position: relative;
    text-align: center;
    animation: modalIn 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 30px 80px rgba(0, 0, 0, 0.6), 0 0 60px rgba(212, 175, 55, 0.15);
}

@keyframes modalIn {
    from { opacity: 0; transform: scale(0.9) translateY(20px); }
    to { opacity: 1; transform: scale(1) translateY(0); }
}

.modal-close {
    position: absolute;
    top: 1rem;
    left: 1rem;
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--border);
    color: var(--text-muted);
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
}

.modal-close:hover {
    background: rgba(244, 67, 54, 0.2);
    border-color: #f44336;
    color: #f44336;
}

.modal-icon {
    width: 80px;
    height: 80px;
    margin: 0 auto 1.5rem;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    color: #000;
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.5);
    animation: iconPulse 2s ease-in-out infinite;
}

@keyframes iconPulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}

.modal-card h3 {
    font-family: var(--ff-display);
    font-size: 1.6rem;
    color: var(--gold);
    margin-bottom: 0.5rem;
}

.modal-card > p {
    color: var(--text-muted);
    margin-bottom: 1.5rem;
    font-size: 0.9rem;
}

.lux-input {
    width: 100%;
    padding: 1rem 1.2rem;
    background: rgba(0, 0, 0, 0.4);
    border: 1px solid var(--border);
    border-radius: 12px;
    color: var(--text);
    font-family: var(--ff-body);
    font-size: 1rem;
    margin-bottom: 1rem;
    transition: all 0.3s;
}

.lux-input:focus {
    outline: none;
    border-color: var(--gold);
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.2);
}

.error-msg {
    color: #f44336;
    font-size: 0.85rem;
    min-height: 20px;
    margin-bottom: 1rem;
}

/* Admin Panel Slide */
.admin-panel {
    position: fixed;
    top: 0;
    left: -100%;
    width: 100%;
    max-width: 480px;
    height: 100vh;
    background: rgba(5, 5, 5, 0.98);
    backdrop-filter: blur(30px);
    border-right: 1px solid var(--border);
    z-index: 2001;
    transition: left 0.5s cubic-bezier(0.4, 0, 0.2, 1);
    overflow-y: auto;
}

.admin-panel.active { left: 0; }

.panel-head {
    padding: 1.5rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    background: rgba(5, 5, 5, 0.98);
    z-index: 10;
}

.panel-head h2 {
    color: var(--gold);
    font-family: var(--ff-display);
    font-size: 1.3rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.close-panel {
    width: 38px;
    height: 38px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--border);
    color: var(--text-muted);
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
}

.close-panel:hover {
    background: rgba(244, 67, 54, 0.2);
    border-color: #f44336;
    color: #f44336;
}

.panel-body { padding: 1.5rem; }

.panel-section {
    margin-bottom: 1.5rem;
    padding: 1.5rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid var(--border);
    border-radius: 16px;
}

.panel-section h3 {
    color: var(--gold);
    font-size: 1rem;
    margin-bottom: 1rem;
}

.upload-glass {
    border: 2px dashed var(--border-hover);
    border-radius: 16px;
    padding: 2rem 1rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.3s;
    background: rgba(212, 175, 55, 0.03);
}

.upload-glass:hover {
    border-color: var(--gold);
    background: rgba(212, 175, 55, 0.08);
}

.upload-icon {
    font-size: 2.5rem;
    color: var(--gold);
    margin-bottom: 0.8rem;
    display: block;
}

.upload-glass p {
    color: var(--text-muted);
    font-size: 0.85rem;
    margin-bottom: 1rem;
}

.upload-progress {
    margin-top: 1rem;
    font-size: 0.85rem;
    color: var(--gold);
}

.img-preview {
    margin-top: 1rem;
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid var(--border);
}

.img-preview img {
    width: 100%;
    height: 180px;
    object-fit: cover;
}

.panel-actions {
    display: flex;
    gap: 1rem;
    margin-top: 1.5rem;
}

.panel-actions button { flex: 1; justify-content: center; }

/* Cart Modal */
.cart-modal-card {
    max-width: 500px;
    text-align: right;
}

.cart-items {
    max-height: 400px;
    overflow-y: auto;
    margin: 1.5rem 0;
}

.cart-item {
    display: flex;
    gap: 1rem;
    padding: 1rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 0.8rem;
    align-items: center;
}

.cart-item img {
    width: 60px;
    height: 60px;
    object-fit: cover;
    border-radius: 8px;
    border: 1px solid var(--border);
}

.cart-item-info { flex: 1; }
.cart-item-info h4 { color: var(--gold); font-size: 0.9rem; margin-bottom: 0.2rem; }
.cart-item-info p { color: var(--text); font-size: 0.85rem; }

.cart-item-remove {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    background: rgba(244, 67, 54, 0.15);
    border: 1px solid rgba(244, 67, 54, 0.3);
    color: #f44336;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s;
}

.cart-item-remove:hover {
    background: rgba(244, 67, 54, 0.3);
    transform: scale(1.1);
}

.empty-cart {
    text-align: center;
    padding: 3rem 1rem;
    color: var(--text-muted);
}

.empty-cart i {
    font-size: 3.5rem;
    color: var(--gold);
    opacity: 0.5;
    margin-bottom: 1rem;
}

.cart-total-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.2rem 0;
    border-top: 1px solid var(--border);
    margin-bottom: 1rem;
    font-size: 1.1rem;
}

.cart-total-row span:last-child {
    font-family: var(--ff-display);
    font-size: 1.5rem;
    font-weight: 900;
}

/* Search Modal */
.search-modal-card {
    max-width: 600px;
}

.search-results {
    max-height: 400px;
    overflow-y: auto;
}

.search-result-item {
    display: flex;
    gap: 1rem;
    padding: 1rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 0.8rem;
    align-items: center;
    cursor: pointer;
    transition: all 0.3s;
    text-align: right;
}

.search-result-item:hover {
    border-color: var(--border-hover);
    background: rgba(212, 175, 55, 0.05);
}

.search-result-item img {
    width: 50px;
    height: 50px;
    object-fit: cover;
    border-radius: 8px;
}

.search-result-item h4 { color: var(--gold); font-size: 0.9rem; }
.search-result-item p { color: var(--text); font-size: 0.85rem; font-weight: 600; }

/* Toast */
.toast-container {
    position: fixed;
    top: 20px;
    right: 20px;
    z-index: 99999;
    display: flex;
    flex-direction: column;
    gap: 0.7rem;
}

.toast {
    padding: 1rem 1.5rem;
    background: rgba(10, 10, 10, 0.95);
    backdrop-filter: blur(20px);
    border: 1px solid var(--border-hover);
    border-radius: 12px;
    color: var(--text);
    font-size: 0.9rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    animation: toastIn 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    max-width: 320px;
}

.toast.success { border-color: rgba(76, 175, 80, 0.6); }
.toast.error { border-color: rgba(244, 67, 54, 0.6); }

@keyframes toastIn {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}
'''
    
    with open('css/admin.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ css/admin.css")


# ============================================================
# 🛒 js/products.js
# ============================================================
def create_products_js():
    js = '''// NABAAFASHION - Products
const productsDB = [
    {id:1, name:"عطر رويال عود", price:350, category:"oud", description:"عود كمبودي فاخر مع مسك أبيض ولمسات ورد طائفي", image:"https://images.unsplash.com/photo-1541643600914-78b084683601?w=600&h=700&fit=crop", badge:"الأكثر مبيعاً"},
    {id:2, name:"ديوان المسك", price:280, category:"musk", description:"مسك أبيض نقي مع عنبر وفانيليا وزعفران", image:"https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?w=600&h=700&fit=crop", badge:"جديد"},
    {id:3, name:"عطر أميري", price:450, category:"oud", description:"عود كمبودي وورد بلغاري وخشب صندل ملكي", image:"https://images.unsplash.com/photo-1523293182086-7651a899d37f?w=600&h=700&fit=crop", badge:"حصري"},
    {id:4, name:"ليالي الشرق", price:220, category:"oriental", description:"ياسمين وعنبر مع قاعدة باتشولي شرقية", image:"https://images.unsplash.com/photo-1587017539504-67cfbddac569?w=600&h=700&fit=crop", badge:""},
    {id:5, name:"زهور الربيع", price:195, category:"floral", description:"أزهار ربيعية مع فواكه منعشة ومسك أبيض", image:"https://images.unsplash.com/photo-1594035910387-fea47794261f?w=600&h=700&fit=crop", badge:""},
    {id:6, name:"المسك الأبيض", price:320, category:"musk", description:"مسك أبيض نقي مع عنبر وورد جوري", image:"https://images.unsplash.com/photo-1615634260167-c8cdede054de?w=600&h=700&fit=crop", badge:"مميز"},
    {id:7, name:"كندورة رجالية", price:550, category:"clothing", description:"كندورة إماراتية من قطن فاخر بخياطة يدوية", image:"https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600&h=700&fit=crop", badge:"خليجي"},
    {id:8, name:"بشت ملكي", price:1200, category:"clothing", description:"بشت خليجي فاخر بتطريز ذهبي من الحرير الطبيعي", image:"https://images.unsplash.com/photo-1592878904946-b3cd8ae243d0?w=600&h=700&fit=crop", badge:"فاخر"},
    {id:9, name:"عباية مطرزة", price:380, category:"clothing", description:"عباية سوداء أنيقة بتطريز يدوي بخيوط ذهبية", image:"https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=600&h=700&fit=crop", badge:""},
    {id:10, name:"غترة وعقال", price:180, category:"clothing", description:"طقم غترة وعقال إماراتي أصلي فاخر", image:"https://images.unsplash.com/photo-1603252109303-2751441dd157?w=600&h=700&fit=crop", badge:"جديد"}
];

let products = JSON.parse(localStorage.getItem('nabaafashionProducts')) || productsDB;
let cart = JSON.parse(localStorage.getItem('nabaafashionCart')) || [];

function saveProducts() { localStorage.setItem('nabaafashionProducts', JSON.stringify(products)); }
function saveCart() { localStorage.setItem('nabaafashionCart', JSON.stringify(cart)); }

const CATEGORY_NAMES = { oud:'عود', musk:'مسك', floral:'زهري', oriental:'شرقي', clothing:'ملابس' };

function displayProducts(filter = 'all') {
    const grid = document.getElementById('productGrid');
    if (!grid) return;
    
    const filtered = filter === 'all' ? products : products.filter(p => p.category === filter);
    
    grid.innerHTML = filtered.map(p => `
        <div class="product-card">
            ${p.badge ? `<span class="product-badge">${p.badge}</span>` : ''}
            <div class="product-img-wrap">
                <img src="${p.image}" alt="${p.name}" class="product-img" loading="lazy"
                     onerror="this.src='https://via.placeholder.com/600x700/1a1a1a/D4AF37?text=NABAA'">
            </div>
            <div class="product-info">
                <div class="product-cat">${CATEGORY_NAMES[p.category] || p.category}</div>
                <h3 class="product-name">${p.name}</h3>
                <p class="product-desc">${p.description}</p>
                <div class="product-foot">
                    <div class="product-price">${p.price} <small>درهم</small></div>
                    <button class="add-btn" onclick="addToCart(${p.id})" aria-label="إضافة">
                        <i class="fas fa-plus"></i>
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

function addToCart(id) {
    const product = products.find(p => p.id === id);
    if (product) {
        cart.push({...product, cartId: Date.now()});
        saveCart();
        updateCartCount();
        showToast('✅ تمت إضافة المنتج للسلة', 'success');
    }
}

function updateCartCount() {
    const c = document.getElementById('cartCount');
    if (c) c.textContent = cart.length;
}

function toggleCart() {
    const m = document.getElementById('cartModal');
    m.classList.toggle('active');
    if (m.classList.contains('active')) displayCart();
}

function displayCart() {
    const c = document.getElementById('cartItems');
    const t = document.getElementById('cartTotal');
    if (!c || !t) return;
    
    if (cart.length === 0) {
        c.innerHTML = `<div class="empty-cart"><i class="fas fa-shopping-bag"></i><p>سلة التسوق فارغة</p></div>`;
        t.textContent = '0 درهم';
        return;
    }
    
    c.innerHTML = cart.map((item, i) => `
        <div class="cart-item">
            <img src="${item.image}" alt="${item.name}">
            <div class="cart-item-info">
                <h4>${item.name}</h4>
                <p>${item.price} درهم</p>
            </div>
            <button class="cart-item-remove" onclick="removeFromCart(${i})">
                <i class="fas fa-trash"></i>
            </button>
        </div>
    `).join('');
    
    const sum = cart.reduce((a, b) => a + b.price, 0);
    t.textContent = `${sum.toLocaleString()} درهم`;
}

function removeFromCart(i) {
    cart.splice(i, 1);
    saveCart();
    updateCartCount();
    displayCart();
    showToast('🗑️ تم حذف المنتج', 'success');
}

function checkout() {
    if (cart.length === 0) { showToast('⚠️ السلة فارغة', 'error'); return; }
    const total = cart.reduce((a, b) => a + b.price, 0);
    showToast(`✅ تم إرسال طلبك! المجموع: ${total.toLocaleString()} درهم`, 'success');
    cart = [];
    saveCart();
    updateCartCount();
    toggleCart();
}

function showToast(msg, type = 'success') {
    const c = document.getElementById('toastContainer');
    if (!c) return;
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.textContent = msg;
    c.appendChild(t);
    setTimeout(() => { t.style.animation = 'toastIn 0.4s reverse'; setTimeout(() => t.remove(), 400); }, 3000);
}

// Filter tabs
document.addEventListener('DOMContentLoaded', () => {
    displayProducts();
    updateCartCount();
    
    document.querySelectorAll('.tab').forEach(tab => {
        tab.addEventListener('click', () => {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            displayProducts(tab.dataset.filter);
        });
    });
});

// Search
function openSearch() {
    document.getElementById('searchModal').classList.add('active');
    setTimeout(() => document.getElementById('searchInput')?.focus(), 100);
}
function closeSearch() { document.getElementById('searchModal').classList.remove('active'); }
function performSearch(q) {
    const r = document.getElementById('searchResults');
    if (!q.trim()) { r.innerHTML = ''; return; }
    const results = products.filter(p => p.name.includes(q) || p.description.includes(q));
    r.innerHTML = results.length ? results.map(p => `
        <div class="search-result-item" onclick="addToCart(${p.id}); closeSearch();">
            <img src="${p.image}" alt="${p.name}">
            <div><h4>${p.name}</h4><p>${p.price} درهم</p></div>
        </div>
    `).join('') : '<p style="text-align:center;color:var(--text-muted);padding:2rem;">لا نتائج</p>';
}
'''
    
    with open('js/products.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ js/products.js")


# ============================================================
# 🔑 js/admin.js
# ============================================================
def create_admin_js():
    js = f'''// Admin Panel + Cloudinary
const CONFIG = window.NABAA_CONFIG || {{
    cloudName: "{CLOUDINARY_CLOUD_NAME}",
    uploadPreset: "{CLOUDINARY_UPLOAD_PRESET}",
    folder: "{CLOUDINARY_FOLDER}",
    adminPin: "{ADMIN_PIN}"
}};

function showAdminLock() {{
    document.getElementById('adminLockModal').classList.add('active');
    setTimeout(() => document.getElementById('adminPasswordInput')?.focus(), 100);
}}

function closeAdminLock() {{
    document.getElementById('adminLockModal').classList.remove('active');
    const inp = document.getElementById('adminPasswordInput');
    if (inp) inp.value = '';
    document.getElementById('pinError').textContent = '';
}}

function verifyPin() {{
    const inp = document.getElementById('adminPasswordInput');
    if (inp?.value.trim() === CONFIG.adminPin) {{
        closeAdminLock();
        openAdminPanel();
        showToast('✅ مرحباً بك', 'success');
    }} else {{
        document.getElementById('pinError').textContent = '❌ رمز غير صحيح';
        inp.value = '';
        inp.focus();
    }}
}}

function openAdminPanel() {{
    document.getElementById('adminPanel').classList.add('active');
    document.body.style.overflow = 'hidden';
}}

function closeAdminPanel() {{
    document.getElementById('adminPanel').classList.remove('active');
    document.body.style.overflow = '';
}}

function resetAdminForm() {{
    document.getElementById('productForm').reset();
    document.getElementById('imagePreview').innerHTML = '';
    document.getElementById('productImage').value = '';
    document.getElementById('uploadProgress').innerHTML = '';
}}

async function uploadToCloudinary(file) {{
    const fd = new FormData();
    fd.append('file', file);
    fd.append('upload_preset', CONFIG.uploadPreset);
    fd.append('folder', CONFIG.folder);
    
    const prog = document.getElementById('uploadProgress');
    prog.innerHTML = '<p>⏳ جاري الرفع...</p>';
    
    try {{
        const res = await fetch(`https://api.cloudinary.com/v1_1/${{CONFIG.cloudName}}/image/upload`, {{
            method: 'POST', body: fd
        }});
        if (!res.ok) throw new Error('فشل الرفع');
        const data = await res.json();
        prog.innerHTML = '<p style="color:#4caf50;">✅ تم الرفع</p>';
        return data.secure_url;
    }} catch (e) {{
        prog.innerHTML = `<p style="color:#f44336;">❌ ${{e.message}}</p>`;
        return new Promise((res) => {{
            const r = new FileReader();
            r.onload = (ev) => res(ev.target.result);
            r.readAsDataURL(file);
        }});
    }}
}}

async function handleImageUpload(e) {{
    const file = e.target.files[0];
    if (!file) return;
    if (file.size > 10*1024*1024) {{
        showToast('⚠️ الحد الأقصى 10MB', 'error');
        return;
    }}
    
    const reader = new FileReader();
    reader.onload = (ev) => {{
        document.getElementById('imagePreview').innerHTML = `<img src="${{ev.target.result}}">`;
    }};
    reader.readAsDataURL(file);
    
    const url = await uploadToCloudinary(file);
    document.getElementById('productImage').value = url;
    if (url.startsWith('http')) {{
        document.getElementById('imagePreview').innerHTML = `<img src="${{url}}">`;
        showToast('✅ تم رفع الصورة', 'success');
    }}
}}

document.addEventListener('DOMContentLoaded', () => {{
    const area = document.getElementById('uploadArea');
    if (area) {{
        ['dragenter', 'dragover'].forEach(ev => area.addEventListener(ev, (e) => {{
            e.preventDefault(); area.classList.add('highlight');
        }}));
        ['dragleave', 'drop'].forEach(ev => area.addEventListener(ev, (e) => {{
            e.preventDefault(); area.classList.remove('highlight');
        }}));
        area.addEventListener('drop', (e) => {{
            const f = e.dataTransfer.files[0];
            if (f?.type.startsWith('image/')) {{
                const inp = document.getElementById('imageUpload');
                const dt = new DataTransfer();
                dt.items.add(f);
                inp.files = dt.files;
                handleImageUpload({{ target: inp }});
            }}
        }});
    }}
    
    const form = document.getElementById('productForm');
    if (form) {{
        form.addEventListener('submit', (e) => {{
            e.preventDefault();
            const name = document.getElementById('productName').value.trim();
            const price = parseFloat(document.getElementById('productPrice').value);
            const category = document.getElementById('productCategory').value;
            const description = document.getElementById('productDescription').value.trim();
            const image = document.getElementById('productImage').value;
            
            if (!name || !price || !category || !description || !image) {{
                showToast('⚠️ ملء الحقول', 'error'); return;
            }}
            
            products.push({{ id: Date.now(), name, price, category, description, image, badge: 'جديد' }});
            saveProducts();
            displayProducts();
            resetAdminForm();
            showToast('✅ تمت الإضافة', 'success');
        }});
    }}
    
    const pwd = document.getElementById('adminPasswordInput');
    if (pwd) pwd.addEventListener('keypress', (e) => {{ if (e.key === 'Enter') verifyPin(); }});
}});
'''
    
    with open('js/admin.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ js/admin.js")


# ============================================================
# 📱 js/app.js - Animations & Interactions
# ============================================================
def create_app_js():
    js = '''// NABAAFASHION - App Interactions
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
'''
    
    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ js/app.js")


# ============================================================
# 🚀 Main
# ============================================================
def main():
    print("=" * 60)
    print(f"🌟 {SITE_NAME} v2.0 - Ultra Luxury Edition")
    print("=" * 60)
    create_directory_structure()
    create_index_html()
    create_luxury_css()
    create_animations_css()
    create_admin_css()
    create_products_js()
    create_admin_js()
    create_app_js()
    print("\n" + "=" * 60)
    print("✅ اكتمل التصميم الفاخر!")
    print("=" * 60)
    print(f"🔐 رمز الأدمن: {ADMIN_PIN}")
    print(f"📧 البريد: {CONTACT_EMAIL}")
    print(f"📱 الهاتف: {CONTACT_PHONE}")


if __name__ == '__main__':
    main()
