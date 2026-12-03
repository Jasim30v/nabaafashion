#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌟 NABAAFASHION - Luxury Perfume & Gulf Clothing Store Generator
Ultra Premium Gold Glass Morphism Design
Cloudinary Integration + Admin Panel + GitHub Actions Ready
"""

import os
import json
import base64

# ============================================================
# ⚙️ الإعدادات الأساسية - قابلة للتعديل
# ============================================================
SITE_NAME = "NABAAFASHION"
ADMIN_PIN = "nabaafashion"  # رمز الدخول للوحة التحكم
ADMIN_EMAIL = "nabaafasion98@gmail.com"
CONTACT_EMAIL = "nabaafasion98@gmail.com"
CONTACT_PHONE = "+9710509307702"

# ☁️ Cloudinary Settings
CLOUDINARY_CLOUD_NAME = "dnmpmysk6"
CLOUDINARY_API_KEY = "gjm22x_m"  # ربع السحابي المرتبط
CLOUDINARY_UPLOAD_PRESET = "nabaafashion_preset"  # Unsigned preset
CLOUDINARY_FOLDER = "nabaafashion"

# 🎨 الألوان الذهبية الفخمة
GOLD_PRIMARY = "#D4AF37"
GOLD_LIGHT = "#F4E4C1"
GOLD_DARK = "#B8960C"
GOLD_DEEP = "#8B6914"


# ============================================================
# 📁 إنشاء هيكل المجلدات
# ============================================================
def create_directory_structure():
    """إنشاء هيكل المجلدات المطلوب"""
    directories = ['css', 'js', 'images', 'assets', '.github/workflows']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ تم إنشاء مجلد: {directory}")


# ============================================================
# 🌐 إنشاء index.html
# ============================================================
def create_index_html():
    """إنشاء ملف index.html الرئيسي"""
    html = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{SITE_NAME} | عطور وملابس خليجية فاخرة</title>
    <meta name="description" content="{SITE_NAME} - متجر العطور والملابس الخليجية الفاخرة بأسعار بالدرهم الإماراتي">
    <meta name="theme-color" content="{GOLD_PRIMARY}">
    <link rel="stylesheet" href="css/glass-morphism.css">
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="css/bubbles.css">
    <link rel="stylesheet" href="css/admin.css">
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700;900&family=Playfair+Display:wght@400;700;900&family=Amiri:wght@400;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
</head>
<body>
    <!-- Animated Bubbles Background -->
    <div class="bubbles-container">
        <div class="bubble bubble-1"></div>
        <div class="bubble bubble-2"></div>
        <div class="bubble bubble-3"></div>
        <div class="bubble bubble-4"></div>
        <div class="bubble bubble-5"></div>
        <div class="bubble bubble-6"></div>
        <div class="bubble bubble-7"></div>
        <div class="bubble bubble-8"></div>
        <div class="bubble bubble-9"></div>
        <div class="bubble bubble-10"></div>
    </div>

    <!-- Floating Gold Particles -->
    <div class="particles" id="particles"></div>

    <!-- Glass Navigation Bar -->
    <nav class="glass-nav">
        <div class="nav-container">
            <div class="logo-section">
                <div class="logo-icon">
                    <i class="fas fa-gem"></i>
                </div>
                <span class="logo-text">{SITE_NAME}</span>
            </div>
            <div class="nav-links">
                <a href="#home" class="nav-link active">الرئيسية</a>
                <a href="#products" class="nav-link">المنتجات</a>
                <a href="#about" class="nav-link">من نحن</a>
                <a href="#contact" class="nav-link">اتصل بنا</a>
                <div class="cart-icon-wrapper" onclick="toggleCart()">
                    <div class="cart-icon">
                        <i class="fas fa-shopping-bag"></i>
                        <span class="cart-badge" id="cartCount">0</span>
                    </div>
                </div>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section id="home" class="hero-section">
        <div class="hero-content">
            <div class="glass-card hero-card">
                <span class="premium-badge">✨ مجموعة حصرية 2026</span>
                <h1 class="hero-title">
                    عطور وملابس<br>
                    <span class="gold-text">خليجية فاخرة</span>
                </h1>
                <p class="hero-description">
                    اكتشف تشكيلتنا المميزة من العطور الفاخرة والملابس الخليجية الأصيلة بأسعار بالدرهم الإماراتي
                </p>
                <div class="hero-actions">
                    <button class="glass-btn primary-btn" onclick="scrollToSection('products')">
                        <i class="fas fa-shopping-bag"></i>
                        تسوق الآن
                    </button>
                    <button class="glass-btn secondary-btn" onclick="scrollToSection('about')">
                        <i class="fas fa-info-circle"></i>
                        اكتشف المزيد
                    </button>
                </div>
            </div>
        </div>
    </section>

    <!-- Features Section -->
    <section class="features-section">
        <div class="features-grid">
            <div class="glass-card feature-card">
                <div class="feature-icon"><i class="fas fa-rocket"></i></div>
                <h3>توصيل سريع</h3>
                <p>توصيل خلال 24 ساعة داخل الإمارات</p>
            </div>
            <div class="glass-card feature-card">
                <div class="feature-icon"><i class="fas fa-shield-check"></i></div>
                <h3>منتجات أصلية</h3>
                <p>ضمان الجودة والأصالة 100%</p>
            </div>
            <div class="glass-card feature-card">
                <div class="feature-icon"><i class="fas fa-gift"></i></div>
                <h3>تغليف فاخر</h3>
                <p>تغليف هدايا خليجي مميز وأنيق</p>
            </div>
            <div class="glass-card feature-card">
                <div class="feature-icon"><i class="fas fa-headset"></i></div>
                <h3>دعم متواصل</h3>
                <p>خدمة عملاء على مدار الساعة</p>
            </div>
        </div>
    </section>

    <!-- Products Section -->
    <section id="products" class="products-section">
        <div class="section-header">
            <span class="section-badge">منتجاتنا</span>
            <h2 class="section-title">مجموعتنا <span class="gold-text">الفاخرة</span></h2>
            <p class="section-description">اكتشف تشكيلتنا من أفخم العطور والملابس الخليجية</p>
        </div>

        <div class="filter-buttons">
            <button class="filter-btn active" onclick="filterProducts('all', event)">
                <i class="fas fa-th-large"></i> الكل
            </button>
            <button class="filter-btn" onclick="filterProducts('oud', event)">
                <i class="fas fa-tree"></i> عود
            </button>
            <button class="filter-btn" onclick="filterProducts('musk', event)">
                <i class="fas fa-feather"></i> مسك
            </button>
            <button class="filter-btn" onclick="filterProducts('floral', event)">
                <i class="fas fa-leaf"></i> زهري
            </button>
            <button class="filter-btn" onclick="filterProducts('oriental', event)">
                <i class="fas fa-moon"></i> شرقي
            </button>
            <button class="filter-btn" onclick="filterProducts('clothing', event)">
                <i class="fas fa-tshirt"></i> ملابس
            </button>
        </div>

        <div class="products-grid" id="productsGrid"></div>
    </section>

    <!-- About Section -->
    <section id="about" class="about-section">
        <div class="about-content">
            <div class="about-text">
                <span class="section-badge">من نحن</span>
                <h2>قصة <span class="gold-text">نبع الأناقة</span></h2>
                <p>{SITE_NAME} هو متجرك الخليجي الأول للعطور والملابس الفاخرة. نقدم أرقى العطور المستوحاة من التراث العربي الأصيل، مع تشكيلة مميزة من الملابس الخليجية الأصيلة (الكندورة، الدشداشة، العبايات، والبشوت)، نمزج بين العراقة والحداثة لنقدم لكم تجربة فريدة.</p>
                <div class="stats-grid">
                    <div class="glass-card stat-card">
                        <span class="stat-number">+1000</span>
                        <span class="stat-label">عميل سعيد</span>
                    </div>
                    <div class="glass-card stat-card">
                        <span class="stat-number">+500</span>
                        <span class="stat-label">منتج حصري</span>
                    </div>
                    <div class="glass-card stat-card">
                        <span class="stat-number">7</span>
                        <span class="stat-label">إمارات</span>
                    </div>
                </div>
            </div>
            <div class="about-image">
                <div class="glass-card image-frame">
                    <div class="frame-content">
                        <i class="fas fa-gem"></i>
                        <span>{SITE_NAME}</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Contact Section -->
    <section id="contact" class="contact-section">
        <div class="section-header">
            <span class="section-badge">اتصل بنا</span>
            <h2 class="section-title">تواصل <span class="gold-text">معنا</span></h2>
        </div>
        <form class="glass-card contact-form" id="contactForm">
            <div class="form-row">
                <div class="input-group">
                    <i class="fas fa-user"></i>
                    <input type="text" placeholder="الاسم الكامل" required>
                </div>
                <div class="input-group">
                    <i class="fas fa-envelope"></i>
                    <input type="email" placeholder="البريد الإلكتروني" required>
                </div>
            </div>
            <div class="input-group">
                <i class="fas fa-comment"></i>
                <textarea placeholder="رسالتك..." rows="5" required></textarea>
            </div>
            <button type="submit" class="glass-btn primary-btn">
                <i class="fas fa-paper-plane"></i>
                إرسال الرسالة
            </button>
        </form>
    </section>

    <!-- Admin Lock Button -->
    <button class="admin-trigger" onclick="showAdminLock()" title="لوحة التحكم">
        <i class="fas fa-lock"></i>
    </button>

    <!-- Admin Lock Modal -->
    <div id="adminLockModal" class="glass-modal">
        <div class="glass-card lock-card">
            <div class="lock-header">
                <div class="lock-icon"><i class="fas fa-shield-halved"></i></div>
                <h2>لوحة التحكم</h2>
                <p>أدخل رمز الدخول للمتابعة</p>
            </div>
            <div class="pin-input-container">
                <div class="input-glass">
                    <i class="fas fa-key"></i>
                    <input type="password" id="adminPasswordInput" placeholder="رمز الدخول (nabaafashion)" 
                           style="text-align:center;font-size:1.1rem;">
                </div>
                <div id="pinError" class="pin-error"></div>
            </div>
            <div class="lock-actions">
                <button class="glass-btn secondary-btn" onclick="closeAdminLock()">
                    <i class="fas fa-times"></i> إلغاء
                </button>
                <button class="glass-btn primary-btn" onclick="verifyPin()">
                    <i class="fas fa-arrow-right"></i> دخول
                </button>
            </div>
        </div>
    </div>

    <!-- Admin Panel -->
    <div id="adminPanel" class="admin-panel glass-panel">
        <div class="panel-header">
            <div class="panel-title">
                <i class="fas fa-gem"></i>
                <h2>إدارة المنتجات</h2>
            </div>
            <button class="close-panel" onclick="closeAdminPanel()">
                <i class="fas fa-times"></i>
            </button>
        </div>
        
        <form id="productForm" class="admin-form">
            <div class="form-section">
                <h3><i class="fas fa-image"></i> صورة المنتج</h3>
                <div class="upload-glass" id="uploadArea">
                    <input type="file" id="imageUpload" accept="image/*" hidden onchange="handleImageUpload(event)">
                    <div class="upload-content">
                        <i class="fas fa-cloud-upload-alt upload-main-icon"></i>
                        <p>اسحب وأفلت الصورة هنا</p>
                        <span class="upload-divider">أو</span>
                        <button type="button" class="glass-btn secondary-btn" onclick="document.getElementById('imageUpload').click()">
                            <i class="fas fa-folder-open"></i> اختر صورة
                        </button>
                        <p class="upload-hint">سيتم الرفع إلى Cloudinary تلقائياً</p>
                    </div>
                </div>
                <div id="uploadProgress" class="upload-progress"></div>
                <div id="imagePreview" class="image-preview-glass"></div>
                <input type="hidden" id="productImage" required>
            </div>

            <div class="form-section">
                <h3><i class="fas fa-info-circle"></i> تفاصيل المنتج</h3>
                <div class="input-glass">
                    <i class="fas fa-tag"></i>
                    <input type="text" id="productName" placeholder="اسم المنتج" required>
                </div>
                <div class="input-glass">
                    <i class="fas fa-money-bill-wave"></i>
                    <input type="number" id="productPrice" placeholder="السعر (درهم إماراتي)" required>
                </div>
                <div class="input-glass">
                    <i class="fas fa-layer-group"></i>
                    <select id="productCategory" required>
                        <option value="">اختر التصنيف...</option>
                        <option value="oud">🪵 عود</option>
                        <option value="musk">🤍 مسك</option>
                        <option value="floral">🌸 زهري</option>
                        <option value="oriental">🌙 شرقي</option>
                        <option value="clothing">👕 ملابس خليجية</option>
                    </select>
                </div>
                <div class="input-glass">
                    <i class="fas fa-align-left"></i>
                    <textarea id="productDescription" placeholder="وصف المنتج..." rows="4" required></textarea>
                </div>
            </div>

            <div class="form-actions">
                <button type="submit" class="glass-btn primary-btn">
                    <i class="fas fa-plus-circle"></i> إضافة المنتج
                </button>
                <button type="button" class="glass-btn secondary-btn" onclick="resetAdminForm()">
                    <i class="fas fa-redo"></i> مسح النموذج
                </button>
            </div>
        </form>
    </div>

    <!-- Shopping Cart Modal -->
    <div id="cartModal" class="glass-modal">
        <div class="glass-card cart-card">
            <div class="cart-header">
                <h2><i class="fas fa-shopping-bag"></i> سلة التسوق</h2>
                <button class="close-cart" onclick="toggleCart()">
                    <i class="fas fa-times"></i>
                </button>
            </div>
            <div id="cartItems" class="cart-items">
                <div class="empty-cart-state">
                    <i class="fas fa-shopping-bag"></i>
                    <p>سلة التسوق فارغة</p>
                    <span>ابدأ التسوق وأضف منتجاتك المفضلة</span>
                </div>
            </div>
            <div class="cart-footer">
                <div class="cart-total">
                    <span>المجموع:</span>
                    <span id="cartTotal" class="total-price">0 درهم</span>
                </div>
                <button class="glass-btn primary-btn full-width" onclick="checkout()">
                    <i class="fas fa-credit-card"></i> إتمام الشراء
                </button>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer class="glass-footer">
        <div class="footer-content">
            <div class="footer-brand">
                <i class="fas fa-gem"></i>
                <h3>{SITE_NAME}</h3>
                <p>عطور وملابس خليجية فاخرة</p>
            </div>
            <div class="footer-links">
                <h4>روابط سريعة</h4>
                <a href="#home">الرئيسية</a>
                <a href="#products">المنتجات</a>
                <a href="#about">من نحن</a>
                <a href="#contact">اتصل بنا</a>
            </div>
            <div class="footer-contact">
                <h4>تواصل معنا</h4>
                <p><i class="fas fa-envelope"></i> {CONTACT_EMAIL}</p>
                <p><i class="fas fa-phone"></i> {CONTACT_PHONE}</p>
                <p><i class="fas fa-map-marker-alt"></i> دبي، الإمارات العربية المتحدة</p>
                <div class="social-icons">
                    <a href="#" class="social-icon"><i class="fab fa-instagram"></i></a>
                    <a href="#" class="social-icon"><i class="fab fa-twitter"></i></a>
                    <a href="https://wa.me/{CONTACT_PHONE.replace('+', '').replace(' ', '')}" class="social-icon" target="_blank"><i class="fab fa-whatsapp"></i></a>
                    <a href="#" class="social-icon"><i class="fab fa-tiktok"></i></a>
                </div>
            </div>
        </div>
        <div class="footer-bottom">
            <p>© 2026 {SITE_NAME} - جميع الحقوق محفوظة | الأسعار بالدرهم الإماراتي (AED)</p>
        </div>
    </footer>

    <!-- Toast Notifications -->
    <div id="toastContainer" class="toast-container"></div>

    <script>
        // تمرير إعدادات Cloudinary إلى JavaScript
        window.NABAA_CONFIG = {{
            cloudName: "{CLOUDINARY_CLOUD_NAME}",
            apiKey: "{CLOUDINARY_API_KEY}",
            uploadPreset: "{CLOUDINARY_UPLOAD_PRESET}",
            folder: "{CLOUDINARY_FOLDER}",
            adminPin: "{ADMIN_PIN}",
            adminEmail: "{ADMIN_EMAIL}"
        }};
    </script>
    <script src="js/products.js"></script>
    <script src="js/admin.js"></script>
    <script src="js/app.js"></script>
</body>
</html>'''
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("✅ تم إنشاء: index.html")


# ============================================================
# 🎨 CSS: glass-morphism.css
# ============================================================
def create_glass_morphism_css():
    css = f'''/* ========================================
   GLASS MORPHISM - NABAAFASHION GOLD THEME
   ======================================== */

:root {{
    --glass-bg: rgba(255, 255, 255, 0.05);
    --glass-border: rgba(255, 255, 255, 0.1);
    --glass-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    --glass-blur: blur(20px);
    
    --gold: {GOLD_PRIMARY};
    --gold-light: {GOLD_LIGHT};
    --gold-dark: {GOLD_DARK};
    --gold-deep: {GOLD_DEEP};
    --gold-gradient: linear-gradient(135deg, {GOLD_DARK} 0%, {GOLD_PRIMARY} 50%, {GOLD_LIGHT} 100%);
    --gold-shine: linear-gradient(135deg, {GOLD_LIGHT} 0%, {GOLD_PRIMARY} 50%, {GOLD_DARK} 100%);
    
    --bg-primary: #050505;
    --bg-secondary: #0f0f0f;
    
    --text-primary: #ffffff;
    --text-secondary: rgba(255, 255, 255, 0.7);
    --text-gold: {GOLD_PRIMARY};
}}

* {{ margin: 0; padding: 0; box-sizing: border-box; }}

body {{
    font-family: 'Cairo', sans-serif;
    background: radial-gradient(ellipse at top, #1a1408 0%, {GOLD_DEEP}10 30%, var(--bg-primary) 100%);
    background-attachment: fixed;
    color: var(--text-primary);
    overflow-x: hidden;
    min-height: 100vh;
    position: relative;
}}

.glass-card {{
    background: var(--glass-bg);
    backdrop-filter: var(--glass-blur);
    -webkit-backdrop-filter: var(--glass-blur);
    border: 1px solid var(--glass-border);
    border-radius: 24px;
    box-shadow: var(--glass-shadow);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}}

.glass-card:hover {{
    border-color: rgba(212, 175, 55, 0.4);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3), 0 0 60px rgba(212, 175, 55, 0.15);
    transform: translateY(-3px);
}}

.glass-btn {{
    padding: 1rem 2rem;
    border-radius: 50px;
    font-weight: 700;
    font-size: 1rem;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    border: 1px solid var(--glass-border);
    font-family: 'Cairo', sans-serif;
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
}}

.glass-btn.primary-btn {{
    background: var(--gold-gradient);
    color: #000;
    border: none;
    box-shadow: 0 8px 32px rgba(212, 175, 55, 0.4), inset 0 0 20px rgba(255, 255, 255, 0.2);
    font-weight: 800;
}}

.glass-btn.primary-btn:hover {{
    transform: translateY(-3px);
    box-shadow: 0 12px 40px rgba(212, 175, 55, 0.6), inset 0 0 30px rgba(255, 255, 255, 0.3);
}}

.glass-btn.secondary-btn {{
    background: rgba(255, 255, 255, 0.05);
    color: var(--text-primary);
}}

.glass-btn.secondary-btn:hover {{
    background: rgba(212, 175, 55, 0.15);
    border-color: rgba(212, 175, 55, 0.5);
}}

.glass-nav {{
    position: fixed;
    top: 20px;
    left: 50%;
    transform: translateX(-50%);
    width: 90%;
    max-width: 1200px;
    background: rgba(5, 5, 5, 0.7);
    backdrop-filter: blur(30px);
    -webkit-backdrop-filter: blur(30px);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 50px;
    padding: 1rem 2rem;
    z-index: 1000;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), 0 0 40px rgba(212, 175, 55, 0.1);
    transition: all 0.3s ease;
}}

.glass-nav.scrolled {{
    top: 10px;
    background: rgba(5, 5, 5, 0.9);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.6), 0 0 60px rgba(212, 175, 55, 0.2);
}}

.nav-container {{
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.logo-section {{
    display: flex;
    align-items: center;
    gap: 0.7rem;
}}

.logo-icon {{
    width: 45px;
    height: 45px;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #000;
    font-size: 1.3rem;
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.6);
    animation: logoGlow 3s ease-in-out infinite;
}}

@keyframes logoGlow {{
    0%, 100% {{ box-shadow: 0 0 20px rgba(212, 175, 55, 0.4); }}
    50% {{ box-shadow: 0 0 45px rgba(212, 175, 55, 0.8); }}
}}

.logo-text {{
    font-family: 'Playfair Display', serif;
    font-size: 1.3rem;
    font-weight: 900;
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 1px;
}}

.nav-links {{
    display: flex;
    align-items: center;
    gap: 2rem;
}}

.nav-link {{
    color: var(--text-secondary);
    text-decoration: none;
    font-weight: 600;
    transition: all 0.3s ease;
    position: relative;
    padding: 0.5rem 0;
}}

.nav-link::after {{
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    width: 0;
    height: 2px;
    background: var(--gold-gradient);
    transition: width 0.3s ease;
}}

.nav-link:hover,
.nav-link.active {{ color: var(--gold); }}
.nav-link:hover::after,
.nav-link.active::after {{ width: 100%; }}

.cart-icon-wrapper {{ position: relative; cursor: pointer; }}

.cart-icon {{
    width: 45px;
    height: 45px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.2rem;
    transition: all 0.3s ease;
}}

.cart-icon:hover {{
    background: rgba(212, 175, 55, 0.2);
    border-color: rgba(212, 175, 55, 0.6);
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.4);
}}

.cart-badge {{
    position: absolute;
    top: -5px;
    right: -5px;
    width: 22px;
    height: 22px;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.7rem;
    font-weight: bold;
    color: #000;
    box-shadow: 0 0 10px rgba(212, 175, 55, 0.6);
}}

.gold-text {{
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}

@keyframes fadeInUp {{
    from {{ opacity: 0; transform: translateY(30px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}

.animate-fadeInUp {{ animation: fadeInUp 0.6s ease forwards; }}

::-webkit-scrollbar {{ width: 8px; }}
::-webkit-scrollbar-track {{ background: rgba(255, 255, 255, 0.05); }}
::-webkit-scrollbar-thumb {{ background: var(--gold-gradient); border-radius: 10px; }}
::-webkit-scrollbar-thumb:hover {{ background: var(--gold-light); }}
'''
    
    with open('css/glass-morphism.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ تم إنشاء: css/glass-morphism.css")


# ============================================================
# 🌊 CSS: bubbles.css
# ============================================================
def create_bubbles_css():
    css = '''/* Animated Bubbles & Gold Particles */
.bubbles-container {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    z-index: 0;
    overflow: hidden;
}

.bubble {
    position: absolute;
    border-radius: 50%;
    background: radial-gradient(circle at 30% 30%, 
        rgba(255, 255, 255, 0.1),
        rgba(212, 175, 55, 0.08),
        transparent 70%);
    border: 1px solid rgba(212, 175, 55, 0.1);
    backdrop-filter: blur(5px);
    animation: floatBubble linear infinite;
}

.bubble-1 { width: 150px; height: 150px; left: 10%; animation-duration: 15s; animation-delay: 0s; }
.bubble-2 { width: 100px; height: 100px; left: 25%; animation-duration: 18s; animation-delay: 2s; }
.bubble-3 { width: 200px; height: 200px; left: 40%; animation-duration: 20s; animation-delay: 4s; }
.bubble-4 { width: 120px; height: 120px; left: 55%; animation-duration: 16s; animation-delay: 1s; }
.bubble-5 { width: 80px; height: 80px; left: 70%; animation-duration: 22s; animation-delay: 3s; }
.bubble-6 { width: 180px; height: 180px; left: 85%; animation-duration: 19s; animation-delay: 5s; }
.bubble-7 { width: 90px; height: 90px; left: 15%; animation-duration: 17s; animation-delay: 2.5s; }
.bubble-8 { width: 160px; height: 160px; left: 50%; animation-duration: 21s; animation-delay: 1.5s; }
.bubble-9 { width: 110px; height: 110px; left: 75%; animation-duration: 23s; animation-delay: 3.5s; }
.bubble-10 { width: 140px; height: 140px; left: 35%; animation-duration: 24s; animation-delay: 4.5s; }

@keyframes floatBubble {
    0% { transform: translateY(100vh) scale(0); opacity: 0; }
    10% { opacity: 0.8; }
    50% { transform: translateY(50vh) translateX(50px) scale(1); opacity: 0.6; }
    90% { opacity: 0.2; }
    100% { transform: translateY(-20vh) translateX(-50px) scale(0.5); opacity: 0; }
}

.particles {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    z-index: 0;
}

.particle {
    position: absolute;
    width: 4px; height: 4px;
    background: radial-gradient(circle, #F4E4C1, #D4AF37);
    border-radius: 50%;
    animation: particleFloat linear infinite;
    box-shadow: 0 0 12px rgba(212, 175, 55, 0.8), 0 0 24px rgba(212, 175, 55, 0.4);
}

@keyframes particleFloat {
    0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
    10% { opacity: 1; }
    90% { opacity: 0.5; }
    100% { transform: translateY(-20vh) rotate(720deg); opacity: 0; }
}
'''
    
    with open('css/bubbles.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ تم إنشاء: css/bubbles.css")


# ============================================================
# 💎 CSS: style.css
# ============================================================
def create_style_css():
    css = '''/* ========================================
   MAIN STYLES - NABAAFASHION
   ======================================== */

.hero-section {
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 2rem;
    position: relative;
    z-index: 1;
}

.hero-card {
    max-width: 750px;
    padding: 4rem;
    text-align: center;
    animation: fadeInUp 1s ease;
    border: 1px solid rgba(212, 175, 55, 0.2);
}

.premium-badge {
    display: inline-block;
    padding: 0.5rem 2rem;
    background: rgba(212, 175, 55, 0.15);
    border: 1px solid rgba(212, 175, 55, 0.4);
    border-radius: 50px;
    color: var(--gold);
    font-weight: 600;
    margin-bottom: 2rem;
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.2);
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 3.5rem;
    margin-bottom: 1.5rem;
    line-height: 1.3;
}

.hero-description {
    color: var(--text-secondary);
    font-size: 1.2rem;
    margin-bottom: 2.5rem;
    line-height: 1.8;
}

.hero-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
    flex-wrap: wrap;
}

.features-section { padding: 5rem 2rem; position: relative; z-index: 1; }

.features-grid {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}

.feature-card { padding: 2.5rem; text-align: center; }

.feature-icon {
    width: 70px; height: 70px;
    margin: 0 auto 1.5rem;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.8rem;
    color: #000;
    box-shadow: 0 0 30px rgba(212, 175, 55, 0.4);
}

.feature-card h3 { margin-bottom: 0.5rem; font-size: 1.3rem; color: var(--gold); }
.feature-card p { color: var(--text-secondary); font-size: 0.9rem; }

.products-section { padding: 5rem 2rem; position: relative; z-index: 1; }

.section-header { text-align: center; margin-bottom: 3rem; }

.section-badge {
    display: inline-block;
    padding: 0.5rem 1.5rem;
    background: rgba(212, 175, 55, 0.1);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 50px;
    color: var(--gold);
    font-weight: 600;
    margin-bottom: 1rem;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    margin-bottom: 1rem;
}

.section-description { color: var(--text-secondary); font-size: 1.1rem; }

.filter-buttons {
    display: flex;
    justify-content: center;
    gap: 1rem;
    margin-bottom: 3rem;
    flex-wrap: wrap;
}

.filter-btn {
    padding: 0.8rem 1.5rem;
    border-radius: 50px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    color: var(--text-secondary);
    cursor: pointer;
    transition: all 0.3s ease;
    font-family: 'Cairo', sans-serif;
    display: flex;
    align-items: center;
    gap: 0.5rem;
    backdrop-filter: blur(10px);
}

.filter-btn.active,
.filter-btn:hover {
    background: var(--gold-gradient);
    color: #000;
    border-color: transparent;
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.4);
}

.products-grid {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
    gap: 2rem;
}

.product-card {
    position: relative;
    overflow: hidden;
    animation: fadeInUp 0.6s ease forwards;
    border: 1px solid rgba(212, 175, 55, 0.15);
}

.product-badge {
    position: absolute;
    top: 1rem; right: 1rem;
    padding: 0.3rem 1rem;
    background: var(--gold-gradient);
    color: #000;
    border-radius: 50px;
    font-size: 0.8rem;
    font-weight: 700;
    z-index: 2;
    box-shadow: 0 0 15px rgba(212, 175, 55, 0.6);
}

.product-image-wrapper {
    position: relative;
    overflow: hidden;
    border-radius: 20px 20px 0 0;
}

.product-image {
    width: 100%;
    height: 350px;
    object-fit: cover;
    transition: transform 0.6s ease;
}

.product-card:hover .product-image { transform: scale(1.1); }

.product-info { padding: 1.5rem; }

.product-name {
    font-size: 1.5rem;
    color: var(--gold);
    margin-bottom: 0.5rem;
    font-family: 'Playfair Display', serif;
}

.product-description {
    color: var(--text-secondary);
    font-size: 0.9rem;
    margin-bottom: 1rem;
    line-height: 1.6;
}

.product-price {
    font-size: 2rem;
    font-weight: 900;
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 1rem;
}

.product-actions { display: flex; gap: 0.5rem; }

.product-actions .glass-btn {
    flex: 1;
    padding: 0.8rem;
    font-size: 0.9rem;
    justify-content: center;
}

.about-section { padding: 5rem 2rem; position: relative; z-index: 1; }

.about-content {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: center;
}

.about-text h2 {
    font-family: 'Playfair Display', serif;
    font-size: 2.5rem;
    margin-bottom: 1rem;
}

.about-text p {
    color: var(--text-secondary);
    line-height: 1.8;
    margin-bottom: 2rem;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
}

.stat-card { text-align: center; padding: 1.5rem; border: 1px solid rgba(212, 175, 55, 0.15); }

.stat-number {
    font-size: 1.8rem;
    font-weight: 900;
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    display: block;
}

.stat-label { color: var(--text-secondary); font-size: 0.9rem; }

.image-frame {
    height: 400px;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 2px solid rgba(212, 175, 55, 0.3);
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.05), rgba(0, 0, 0, 0.3));
}

.frame-content { text-align: center; font-size: 1.5rem; color: var(--gold); }

.frame-content i {
    font-size: 5rem;
    margin-bottom: 1rem;
    filter: drop-shadow(0 0 30px rgba(212, 175, 55, 0.8));
}

.contact-section { padding: 5rem 2rem; position: relative; z-index: 1; }

.contact-form { max-width: 600px; margin: 0 auto; padding: 3rem; }

.form-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-bottom: 1rem;
}

.input-group { position: relative; margin-bottom: 1rem; }

.input-group i {
    position: absolute;
    right: 1rem;
    top: 50%;
    transform: translateY(-50%);
    color: var(--gold);
}

.input-group input,
.input-group textarea {
    width: 100%;
    padding: 1rem 3rem 1rem 1rem;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    border-radius: 15px;
    color: var(--text-primary);
    font-family: 'Cairo', sans-serif;
    transition: all 0.3s ease;
}

.input-group input:focus,
.input-group textarea:focus {
    outline: none;
    border-color: var(--gold);
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.2);
}

.glass-footer {
    background: rgba(5, 5, 5, 0.8);
    backdrop-filter: blur(20px);
    border-top: 1px solid rgba(212, 175, 55, 0.2);
    padding: 4rem 2rem 2rem;
    position: relative;
    z-index: 1;
}

.footer-content {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
}

.footer-brand i { font-size: 2rem; color: var(--gold); }

.footer-brand h3 {
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0.5rem 0;
}

.footer-links a {
    display: block;
    color: var(--text-secondary);
    text-decoration: none;
    padding: 0.3rem 0;
    transition: color 0.3s ease;
}

.footer-links a:hover { color: var(--gold); }

.social-icons { display: flex; gap: 1rem; margin-top: 1rem; }

.social-icon {
    width: 40px; height: 40px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--text-secondary);
    transition: all 0.3s ease;
    text-decoration: none;
}

.social-icon:hover {
    background: var(--gold-gradient);
    color: #000;
    border-color: transparent;
    box-shadow: 0 0 20px rgba(212, 175, 55, 0.5);
}

.footer-bottom {
    text-align: center;
    padding-top: 2rem;
    margin-top: 2rem;
    border-top: 1px solid rgba(212, 175, 55, 0.1);
    color: var(--text-secondary);
}

.modal {
    display: none;
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(10px);
    z-index: 2000;
    align-items: center;
    justify-content: center;
}

.modal.active { display: flex; }

.toast-container {
    position: fixed;
    top: 20px; right: 20px;
    z-index: 3000;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
}

.toast {
    padding: 1rem 2rem;
    background: rgba(5, 5, 5, 0.9);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 15px;
    color: var(--text-primary);
    animation: slideInRight 0.3s ease;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3), 0 0 20px rgba(212, 175, 55, 0.2);
}

.toast.success { border-color: rgba(76, 175, 80, 0.5); }
.toast.error { border-color: rgba(244, 67, 54, 0.5); }

@keyframes slideInRight {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

.full-width { width: 100%; justify-content: center; }

@media (max-width: 768px) {
    .hero-title { font-size: 2.5rem; }
    .about-content { grid-template-columns: 1fr; }
    .products-grid { grid-template-columns: 1fr; }
    .form-row { grid-template-columns: 1fr; }
    .glass-nav { width: 95%; padding: 0.8rem 1rem; }
    .logo-text { font-size: 1rem; }
    .section-title { font-size: 2rem; }
}
'''
    
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ تم إنشاء: css/style.css")


# ============================================================
# 🔐 CSS: admin.css
# ============================================================
def create_admin_css():
    css = '''/* ========================================
   ADMIN PANEL & PIN LOCK - NABAAFASHION
   ======================================== */

.admin-trigger {
    position: fixed;
    bottom: 30px; left: 30px;
    width: 60px; height: 60px;
    border-radius: 50%;
    background: rgba(5, 5, 5, 0.8);
    backdrop-filter: blur(20px);
    border: 2px solid rgba(212, 175, 55, 0.4);
    color: var(--gold);
    font-size: 1.5rem;
    cursor: pointer;
    z-index: 999;
    transition: all 0.3s ease;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3), 0 0 20px rgba(212, 175, 55, 0.3);
}

.admin-trigger:hover {
    transform: scale(1.1);
    border-color: var(--gold);
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.6);
}

.glass-modal {
    display: none;
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(10px);
    z-index: 2000;
    align-items: center;
    justify-content: center;
}

.glass-modal.active { display: flex; }

.lock-card {
    width: 90%;
    max-width: 450px;
    padding: 3rem;
    text-align: center;
    animation: scaleIn 0.3s ease;
    border: 1px solid rgba(212, 175, 55, 0.3);
}

@keyframes scaleIn {
    from { transform: scale(0.9); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
}

.lock-header { margin-bottom: 2rem; }

.lock-icon {
    width: 80px; height: 80px;
    margin: 0 auto 1.5rem;
    background: var(--gold-gradient);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 2rem;
    color: #000;
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.5);
    animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}

.lock-header h2 { font-size: 1.8rem; margin-bottom: 0.5rem; color: var(--gold); }
.lock-header p { color: var(--text-secondary); }

.pin-input-container { margin-bottom: 2rem; }

.pin-error {
    color: #f44336;
    font-size: 0.9rem;
    min-height: 20px;
    margin-top: 0.5rem;
}

.lock-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
}

.admin-panel {
    position: fixed;
    top: 0; left: -100%;
    width: 100%;
    max-width: 500px;
    height: 100vh;
    background: rgba(5, 5, 5, 0.98);
    backdrop-filter: blur(30px);
    border-right: 1px solid rgba(212, 175, 55, 0.3);
    z-index: 2001;
    transition: left 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    overflow-y: auto;
}

.admin-panel.active { left: 0; }

.panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.5rem;
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
    position: sticky;
    top: 0;
    background: rgba(5, 5, 5, 0.98);
    backdrop-filter: blur(30px);
    z-index: 10;
}

.panel-title {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    color: var(--gold);
}

.close-panel {
    width: 40px; height: 40px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    color: var(--text-secondary);
    cursor: pointer;
    transition: all 0.3s ease;
    display: flex;
    align-items: center;
    justify-content: center;
}

.close-panel:hover {
    background: rgba(244, 67, 54, 0.2);
    border-color: #f44336;
    color: #f44336;
}

.admin-form { padding: 1.5rem; }

.form-section {
    margin-bottom: 2rem;
    padding: 1.5rem;
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(212, 175, 55, 0.15);
    border-radius: 20px;
}

.form-section h3 {
    margin-bottom: 1.5rem;
    color: var(--gold);
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 1.1rem;
}

.upload-glass {
    border: 2px dashed rgba(212, 175, 55, 0.3);
    border-radius: 20px;
    padding: 2rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.3s ease;
    background: rgba(212, 175, 55, 0.03);
}

.upload-glass:hover,
.upload-glass.highlight {
    border-color: var(--gold);
    background: rgba(212, 175, 55, 0.08);
    box-shadow: 0 0 30px rgba(212, 175, 55, 0.2);
}

.upload-main-icon {
    font-size: 3rem;
    color: var(--gold);
    margin-bottom: 1rem;
    filter: drop-shadow(0 0 15px rgba(212, 175, 55, 0.5));
}

.upload-divider {
    display: block;
    margin: 0.5rem 0;
    color: var(--text-secondary);
}

.upload-hint {
    font-size: 0.8rem;
    color: var(--text-secondary);
    margin-top: 0.5rem;
}

.upload-progress { margin-top: 1rem; color: var(--gold); }

.image-preview-glass {
    margin-top: 1rem;
    border-radius: 15px;
    overflow: hidden;
    border: 1px solid rgba(212, 175, 55, 0.3);
}

.image-preview-glass img {
    width: 100%;
    height: 200px;
    object-fit: cover;
}

.input-glass {
    position: relative;
    margin-bottom: 1rem;
}

.input-glass i {
    position: absolute;
    right: 1rem;
    top: 50%;
    transform: translateY(-50%);
    color: var(--gold);
    z-index: 1;
}

.input-glass input,
.input-glass select,
.input-glass textarea {
    width: 100%;
    padding: 1rem 3rem 1rem 1rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 15px;
    color: var(--text-primary);
    font-family: 'Cairo', sans-serif;
    transition: all 0.3s ease;
}

.input-glass select { cursor: pointer; }

.input-glass select option {
    background: #1a1a1a;
    color: var(--text-primary);
}

.input-glass input:focus,
.input-glass select:focus,
.input-glass textarea:focus {
    outline: none;
    border-color: var(--gold);
    box-shadow: 0 0 25px rgba(212, 175, 55, 0.2);
}

.input-glass textarea {
    resize: vertical;
    min-height: 100px;
}

.form-actions {
    display: flex;
    gap: 1rem;
    margin-top: 2rem;
}

.form-actions .glass-btn {
    flex: 1;
    justify-content: center;
}

.cart-card {
    width: 90%;
    max-width: 500px;
    max-height: 80vh;
    overflow-y: auto;
    animation: scaleIn 0.3s ease;
    border: 1px solid rgba(212, 175, 55, 0.3);
}

.cart-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.5rem;
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
}

.cart-header h2 {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    color: var(--gold);
}

.close-cart {
    width: 35px; height: 35px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--glass-border);
    color: var(--text-secondary);
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.3s ease;
}

.close-cart:hover {
    background: rgba(244, 67, 54, 0.2);
    border-color: #f44336;
    color: #f44336;
}

.cart-items { padding: 1.5rem; }

.empty-cart-state {
    text-align: center;
    padding: 3rem;
    color: var(--text-secondary);
}

.empty-cart-state i {
    font-size: 4rem;
    color: var(--gold);
    margin-bottom: 1rem;
    opacity: 0.5;
}

.cart-footer {
    padding: 1.5rem;
    border-top: 1px solid rgba(212, 175, 55, 0.2);
}

.cart-total {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
    font-size: 1.2rem;
}

.total-price {
    font-weight: 900;
    background: var(--gold-gradient);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

@media (max-width: 768px) {
    .admin-panel { max-width: 100%; }
}
'''
    
    with open('css/admin.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("✅ تم إنشاء: css/admin.css")


# ============================================================
# 🛒 JS: products.js
# ============================================================
def create_products_js():
    js = '''// ============================================
// NABAAFASHION - Products Database & Logic
// ============================================

const productsDB = [
    {
        id: 1,
        name: "عطر رويال عود",
        price: 350,
        category: "oud",
        description: "عطر فاخر يجمع بين خشب العود الطبيعي والمسك الأبيض مع لمسات من الورد الطائفي",
        image: "https://images.unsplash.com/photo-1541643600914-78b084683601?w=600&h=700&fit=crop",
        badge: "الأكثر مبيعاً"
    },
    {
        id: 2,
        name: "عطر ديوان المسك",
        price: 280,
        category: "musk",
        description: "مزيج ساحر من المسك الأبيض والعنبر مع نغمات الفانيليا والزعفران",
        image: "https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?w=600&h=700&fit=crop",
        badge: "جديد"
    },
    {
        id: 3,
        name: "عطر أميري",
        price: 450,
        category: "oud",
        description: "تركيبة ملكية من العود الكمبودي والورد البلغاري مع خشب الصندل",
        image: "https://images.unsplash.com/photo-1523293182086-7651a899d37f?w=600&h=700&fit=crop",
        badge: "حصري"
    },
    {
        id: 4,
        name: "عطر ليالي الشرق",
        price: 220,
        category: "oriental",
        description: "عطر شرقي أصيل يمزج بين الياسمين والعنبر مع قاعدة من الباتشولي",
        image: "https://images.unsplash.com/photo-1587017539504-67cfbddac569?w=600&h=700&fit=crop",
        badge: ""
    },
    {
        id: 5,
        name: "عطر زهور الربيع",
        price: 195,
        category: "floral",
        description: "باقة من أزهار الربيع مع لمسات من الفواكه المنعشة والمسك الأبيض",
        image: "https://images.unsplash.com/photo-1594035910387-fea47794261f?w=600&h=700&fit=crop",
        badge: ""
    },
    {
        id: 6,
        name: "عطر المسك الأبيض",
        price: 320,
        category: "musk",
        description: "مسك أبيض نقي مع لمسات من العنبر والورد الجوري",
        image: "https://images.unsplash.com/photo-1615634260167-c8cdede054de?w=600&h=700&fit=crop",
        badge: "مميز"
    },
    {
        id: 7,
        name: "كندورة رجالية فاخرة",
        price: 550,
        category: "clothing",
        description: "كندورة إماراتية بيضاء من القطن الفاخر بتصميم عصري وخياطة يدوية",
        image: "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?w=600&h=700&fit=crop",
        badge: "خليجي"
    },
    {
        id: 8,
        name: "بشت ملكي",
        price: 1200,
        category: "clothing",
        description: "بشت خليجي فاخر بتطريز ذهبي من الحرير الطبيعي - مناسب للمناسبات",
        image: "https://images.unsplash.com/photo-1592878904946-b3cd8ae243d0?w=600&h=700&fit=crop",
        badge: "فاخر"
    },
    {
        id: 9,
        name: "عباية خليجية مطرزة",
        price: 380,
        category: "clothing",
        description: "عباية سوداء أنيقة بتطريز يدوي دقيق من الخيوط الذهبية والفضية",
        image: "https://images.unsplash.com/photo-1601924994987-69e26d50dc26?w=600&h=700&fit=crop",
        badge: ""
    },
    {
        id: 10,
        name: "غترة وعقال فاخر",
        price: 180,
        category: "clothing",
        description: "طقم غترة وعقال إماراتي أصلي من أجود أنواع القماش",
        image: "https://images.unsplash.com/photo-1603252109303-2751441dd157?w=600&h=700&fit=crop",
        badge: "جديد"
    }
];

let products = JSON.parse(localStorage.getItem('nabaafashionProducts')) || productsDB;
let cart = JSON.parse(localStorage.getItem('nabaafashionCart')) || [];

function saveProducts() {
    localStorage.setItem('nabaafashionProducts', JSON.stringify(products));
}

function saveCart() {
    localStorage.setItem('nabaafashionCart', JSON.stringify(cart));
}

function displayProducts(filterCategory = 'all') {
    const grid = document.getElementById('productsGrid');
    if (!grid) return;
    
    const filtered = filterCategory === 'all' 
        ? products 
        : products.filter(p => p.category === filterCategory);
    
    grid.innerHTML = filtered.map(product => `
        <div class="glass-card product-card">
            ${product.badge ? `<span class="product-badge">${product.badge}</span>` : ''}
            <div class="product-image-wrapper">
                <img src="${product.image}" alt="${product.name}" class="product-image" 
                     onerror="this.src='https://via.placeholder.com/600x700/1a1a1a/D4AF37?text=NABAAFASHION'">
            </div>
            <div class="product-info">
                <h3 class="product-name">${product.name}</h3>
                <p class="product-description">${product.description}</p>
                <div class="product-price">${product.price} درهم</div>
                <div class="product-actions">
                    <button class="glass-btn primary-btn" onclick="addToCart(${product.id})">
                        <i class="fas fa-shopping-cart"></i> إضافة للسلة
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

function filterProducts(category, event) {
    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    if (event && event.target) {
        const btn = event.target.closest('.filter-btn');
        if (btn) btn.classList.add('active');
    }
    displayProducts(category);
}

function addToCart(productId) {
    const product = products.find(p => p.id === productId);
    if (product) {
        cart.push({...product});
        saveCart();
        updateCartCount();
        showToast('✅ تمت إضافة المنتج إلى السلة', 'success');
    }
}

function updateCartCount() {
    const count = document.getElementById('cartCount');
    if (count) count.textContent = cart.length;
}

function toggleCart() {
    const modal = document.getElementById('cartModal');
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) displayCartItems();
}

function displayCartItems() {
    const container = document.getElementById('cartItems');
    const total = document.getElementById('cartTotal');
    if (!container || !total) return;
    
    if (cart.length === 0) {
        container.innerHTML = `
            <div class="empty-cart-state">
                <i class="fas fa-shopping-bag"></i>
                <p>سلة التسوق فارغة</p>
                <span>ابدأ التسوق وأضف منتجاتك المفضلة</span>
            </div>
        `;
        total.textContent = '0 درهم';
        return;
    }
    
    container.innerHTML = cart.map((item, index) => `
        <div style="display:flex;gap:1rem;padding:1rem;border-bottom:1px solid rgba(212,175,55,0.15);align-items:center;">
            <img src="${item.image}" alt="${item.name}" style="width:70px;height:70px;object-fit:cover;border-radius:12px;border:1px solid rgba(212,175,55,0.3);">
            <div style="flex:1;">
                <h4 style="color:var(--gold);margin-bottom:0.3rem;">${item.name}</h4>
                <p style="font-weight:700;color:var(--text-primary);">${item.price} درهم</p>
            </div>
            <button onclick="removeFromCart(${index})" style="background:rgba(244,67,54,0.1);border:1px solid rgba(244,67,54,0.3);color:#f44336;width:35px;height:35px;border-radius:50%;cursor:pointer;">
                <i class="fas fa-trash"></i>
            </button>
        </div>
    `).join('');
    
    const sum = cart.reduce((acc, item) => acc + item.price, 0);
    total.textContent = `${sum.toLocaleString()} درهم`;
}

function removeFromCart(index) {
    cart.splice(index, 1);
    saveCart();
    updateCartCount();
    displayCartItems();
    showToast('🗑️ تم حذف المنتج من السلة', 'success');
}

function checkout() {
    if (cart.length === 0) {
        showToast('⚠️ سلة التسوق فارغة', 'error');
        return;
    }
    
    const total = cart.reduce((acc, item) => acc + item.price, 0);
    showToast(`✅ تم إرسال طلبك بنجاح! المجموع: ${total.toLocaleString()} درهم`, 'success');
    cart = [];
    saveCart();
    updateCartCount();
    toggleCart();
}

function showToast(message, type = 'success') {
    const container = document.getElementById('toastContainer');
    if (!container) return;
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'slideInRight 0.3s ease reverse';
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

function scrollToSection(id) {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });
}

document.addEventListener('DOMContentLoaded', () => {
    displayProducts();
    updateCartCount();
});
'''
    
    with open('js/products.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ تم إنشاء: js/products.js")


# ============================================================
# 🔑 JS: admin.js (مع Cloudinary)
# ============================================================
def create_admin_js():
    js = f'''// ============================================
// NABAAFASHION - Admin Panel + Cloudinary Upload
// ============================================

const CONFIG = window.NABAA_CONFIG || {{
    cloudName: "{CLOUDINARY_CLOUD_NAME}",
    apiKey: "{CLOUDINARY_API_KEY}",
    uploadPreset: "{CLOUDINARY_UPLOAD_PRESET}",
    folder: "{CLOUDINARY_FOLDER}",
    adminPin: "{ADMIN_PIN}",
    adminEmail: "{ADMIN_EMAIL}"
}};

let uploadedImageUrl = '';

function showAdminLock() {{
    document.getElementById('adminLockModal').classList.add('active');
    setTimeout(() => document.getElementById('adminPasswordInput')?.focus(), 100);
}}

function closeAdminLock() {{
    document.getElementById('adminLockModal').classList.remove('active');
    const input = document.getElementById('adminPasswordInput');
    if (input) input.value = '';
    document.getElementById('pinError').textContent = '';
}}

function verifyPin() {{
    const input = document.getElementById('adminPasswordInput');
    const entered = input?.value.trim();
    
    if (entered === CONFIG.adminPin) {{
        closeAdminLock();
        openAdminPanel();
        showToast('✅ مرحباً بك في لوحة التحكم', 'success');
    }} else {{
        document.getElementById('pinError').textContent = '❌ رمز الدخول غير صحيح';
        input.value = '';
        input.focus();
    }}
}}

function openAdminPanel() {{
    document.getElementById('adminPanel').classList.add('active');
}}

function closeAdminPanel() {{
    document.getElementById('adminPanel').classList.remove('active');
}}

function resetAdminForm() {{
    document.getElementById('productForm').reset();
    uploadedImageUrl = '';
    document.getElementById('imagePreview').innerHTML = '';
    document.getElementById('productImage').value = '';
    document.getElementById('uploadProgress').innerHTML = '';
}}

// ☁️ Cloudinary Upload
async function uploadToCloudinary(file) {{
    const formData = new FormData();
    formData.append('file', file);
    formData.append('upload_preset', CONFIG.uploadPreset);
    formData.append('folder', CONFIG.folder);
    
    const uploadUrl = `https://api.cloudinary.com/v1_1/${{CONFIG.cloudName}}/image/upload`;
    
    const progressEl = document.getElementById('uploadProgress');
    if (progressEl) progressEl.innerHTML = '<p style="color: var(--gold);">⏳ جاري رفع الصورة إلى Cloudinary...</p>';
    
    try {{
        const response = await fetch(uploadUrl, {{
            method: 'POST',
            body: formData
        }});
        
        if (!response.ok) {{
            throw new Error('فشل الرفع - تأكد من إعدادات Cloudinary');
        }}
        
        const data = await response.json();
        
        if (progressEl) progressEl.innerHTML = '<p style="color: #4caf50;">✅ تم رفع الصورة بنجاح</p>';
        
        return data.secure_url;
    }} catch (error) {{
        console.error('Cloudinary upload error:', error);
        if (progressEl) progressEl.innerHTML = `<p style="color: #f44336;">❌ فشل الرفع: ${{error.message}}</p>`;
        
        // Fallback: Base64 for preview only
        return new Promise((resolve) => {{
            const reader = new FileReader();
            reader.onload = (e) => resolve(e.target.result);
            reader.readAsDataURL(file);
        }});
    }}
}}

async function handleImageUpload(event) {{
    const file = event.target.files[0];
    if (!file) return;
    
    if (file.size > 10 * 1024 * 1024) {{
        showToast('⚠️ حجم الصورة كبير جداً (الحد الأقصى 10MB)', 'error');
        return;
    }}
    
    // Show preview first
    const reader = new FileReader();
    reader.onload = (e) => {{
        document.getElementById('imagePreview').innerHTML = `
            <img src="${{e.target.result}}" alt="Preview">
        `;
    }};
    reader.readAsDataURL(file);
    
    // Upload to Cloudinary
    const cloudUrl = await uploadToCloudinary(file);
    uploadedImageUrl = cloudUrl;
    document.getElementById('productImage').value = cloudUrl;
    
    if (cloudUrl.startsWith('http')) {{
        document.getElementById('imagePreview').innerHTML = `
            <img src="${{cloudUrl}}" alt="Preview">
        `;
        showToast('✅ تم رفع الصورة بنجاح إلى Cloudinary', 'success');
    }}
}}

// Drag & Drop
document.addEventListener('DOMContentLoaded', () => {{
    const uploadArea = document.getElementById('uploadArea');
    if (uploadArea) {{
        uploadArea.addEventListener('dragover', (e) => {{
            e.preventDefault();
            uploadArea.classList.add('highlight');
        }});
        uploadArea.addEventListener('dragleave', () => {{
            uploadArea.classList.remove('highlight');
        }});
        uploadArea.addEventListener('drop', (e) => {{
            e.preventDefault();
            uploadArea.classList.remove('highlight');
            const file = e.dataTransfer.files[0];
            if (file && file.type.startsWith('image/')) {{
                const input = document.getElementById('imageUpload');
                const dt = new DataTransfer();
                dt.items.add(file);
                input.files = dt.files;
                handleImageUpload({{ target: input }});
            }}
        }});
    }}
    
    // Product Form Submit
    const productForm = document.getElementById('productForm');
    if (productForm) {{
        productForm.addEventListener('submit', async (e) => {{
            e.preventDefault();
            
            const name = document.getElementById('productName').value.trim();
            const price = parseFloat(document.getElementById('productPrice').value);
            const category = document.getElementById('productCategory').value;
            const description = document.getElementById('productDescription').value.trim();
            const image = document.getElementById('productImage').value;
            
            if (!name || !price || !category || !description || !image) {{
                showToast('⚠️ يرجى ملء جميع الحقول المطلوبة', 'error');
                return;
            }}
            
            const newProduct = {{
                id: Date.now(),
                name,
                price,
                category,
                description,
                image,
                badge: 'جديد'
            }};
            
            products.push(newProduct);
            saveProducts();
            displayProducts();
            resetAdminForm();
            showToast('✅ تمت إضافة المنتج بنجاح', 'success');
        }});
    }}
    
    // Enter key for PIN
    const passwordInput = document.getElementById('adminPasswordInput');
    if (passwordInput) {{
        passwordInput.addEventListener('keypress', (e) => {{
            if (e.key === 'Enter') verifyPin();
        }});
    }}
}});
'''
    
    with open('js/admin.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ تم إنشاء: js/admin.js")


# ============================================================
# 📱 JS: app.js
# ============================================================
def create_app_js():
    js = '''// ============================================
// NABAAFASHION - App Initialization
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    // Create floating gold particles
    const particlesContainer = document.getElementById('particles');
    if (particlesContainer) {
        for (let i = 0; i < 40; i++) {
            const particle = document.createElement('div');
            particle.className = 'particle';
            particle.style.left = Math.random() * 100 + '%';
            particle.style.animationDuration = (Math.random() * 10 + 10) + 's';
            particle.style.animationDelay = (Math.random() * 10) + 's';
            particle.style.opacity = Math.random() * 0.6 + 0.3;
            particle.style.width = (Math.random() * 4 + 2) + 'px';
            particle.style.height = particle.style.width;
            particlesContainer.appendChild(particle);
        }
    }
    
    // Navbar scroll effect
    const nav = document.querySelector('.glass-nav');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            nav?.classList.add('scrolled');
        } else {
            nav?.classList.remove('scrolled');
        }
    });
    
    // Smooth scroll for nav links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const target = link.getAttribute('href');
            if (target && target.startsWith('#')) {
                const section = document.querySelector(target);
                section?.scrollIntoView({ behavior: 'smooth' });
            }
            document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
            link.classList.add('active');
        });
    });
    
    // Contact form
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            showToast('✅ تم إرسال رسالتك بنجاح، سنتواصل معك قريباً', 'success');
            contactForm.reset();
        });
    }
    
    // Close modals on backdrop click
    document.querySelectorAll('.modal, .glass-modal').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('active');
            }
        });
    });
    
    // ESC key to close modals
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            document.querySelectorAll('.modal.active, .glass-modal.active').forEach(m => m.classList.remove('active'));
        }
    });
});
'''
    
    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("✅ تم إنشاء: js/app.js")


# ============================================================
# 📄 .nojekyll (لتجاوز Jekyll في GitHub Pages)
# ============================================================
def create_nojekyll():
    with open('.nojekyll', 'w') as f:
        f.write('')
    print("✅ تم إنشاء: .nojekyll")


# ============================================================
# 📖 README.md
# ============================================================
def create_readme():
    readme = f'''# 🌟 {SITE_NAME}

متجر العطور والملابس الخليجية الفاخرة - أسعار بالدرهم الإماراتي

## 📞 التواصل
- 📧 البريد: {CONTACT_EMAIL}
- 📱 الهاتف: {CONTACT_PHONE}
- 📍 الموقع: دبي، الإمارات العربية المتحدة

## 🎨 المميزات
- تصميم Glass Morphism ذهبي فخم
- عرض المنتجات بالدرهم الإماراتي
- رفع الصور عبر Cloudinary تلقائياً
- لوحة تحكم محمية بكلمة مرور
- سلة تسوق متكاملة
- تصميم متجاوب لجميع الأجهزة

## 🔐 لوحة التحكم
- **رمز الدخول**: `{ADMIN_PIN}`
- **البريد الإداري**: {ADMIN_EMAIL}

## ☁️ Cloudinary
- **Cloud Name**: {CLOUDINARY_CLOUD_NAME}
- **API Key**: {CLOUDINARY_API_KEY}

## 📦 النشر
الموقع منشور على GitHub Pages.

---
© 2026 {SITE_NAME} - جميع الحقوق محفوظة
'''
    
    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme)
    print("✅ تم إنشاء: README.md")


# ============================================================
# 🚀 الدالة الرئيسية
# ============================================================
def main():
    print("=" * 60)
    print(f"🌟 إنشاء موقع {SITE_NAME}")
    print("=" * 60)
    
    print("\n📁 إنشاء هيكل المجلدات...")
    create_directory_structure()
    
    print("\n📄 إنشاء الملفات...")
    create_index_html()
    create_glass_morphism_css()
    create_bubbles_css()
    create_style_css()
    create_admin_css()
    create_products_js()
    create_admin_js()
    create_app_js()
    create_nojekyll()
    create_readme()
    
    print("\n" + "=" * 60)
    print("✅ تم إنشاء الموقع بنجاح!")
    print("=" * 60)
    print(f"\n🌐 اسم الموقع: {SITE_NAME}")
    print(f"📧 البريد: {CONTACT_EMAIL}")
    print(f"📱 الهاتف: {CONTACT_PHONE}")
    print(f"🔐 رمز الأدمن: {ADMIN_PIN}")
    print(f"☁️ Cloudinary: {CLOUDINARY_CLOUD_NAME}")
    print(f"\n🚀 الموقع جاهز للرفع على GitHub Pages")


if __name__ == '__main__':
    main()
