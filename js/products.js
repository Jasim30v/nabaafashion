// NABAAFASHION - Products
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
