// ============================================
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
