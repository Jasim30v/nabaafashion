// Admin Panel + Cloudinary
const CONFIG = window.NABAA_CONFIG || {
    cloudName: "dnmpmysk6",
    uploadPreset: "nabaafashion_preset",
    folder: "nabaafashion",
    adminPin: "nabaafashion"
};

function showAdminLock() {
    document.getElementById('adminLockModal').classList.add('active');
    setTimeout(() => document.getElementById('adminPasswordInput')?.focus(), 100);
}

function closeAdminLock() {
    document.getElementById('adminLockModal').classList.remove('active');
    const inp = document.getElementById('adminPasswordInput');
    if (inp) inp.value = '';
    document.getElementById('pinError').textContent = '';
}

function verifyPin() {
    const inp = document.getElementById('adminPasswordInput');
    if (inp?.value.trim() === CONFIG.adminPin) {
        closeAdminLock();
        openAdminPanel();
        showToast('✅ مرحباً بك', 'success');
    } else {
        document.getElementById('pinError').textContent = '❌ رمز غير صحيح';
        inp.value = '';
        inp.focus();
    }
}

function openAdminPanel() {
    document.getElementById('adminPanel').classList.add('active');
    document.body.style.overflow = 'hidden';
}

function closeAdminPanel() {
    document.getElementById('adminPanel').classList.remove('active');
    document.body.style.overflow = '';
}

function resetAdminForm() {
    document.getElementById('productForm').reset();
    document.getElementById('imagePreview').innerHTML = '';
    document.getElementById('productImage').value = '';
    document.getElementById('uploadProgress').innerHTML = '';
}

async function uploadToCloudinary(file) {
    const fd = new FormData();
    fd.append('file', file);
    fd.append('upload_preset', CONFIG.uploadPreset);
    fd.append('folder', CONFIG.folder);
    
    const prog = document.getElementById('uploadProgress');
    prog.innerHTML = '<p>⏳ جاري الرفع...</p>';
    
    try {
        const res = await fetch(`https://api.cloudinary.com/v1_1/${CONFIG.cloudName}/image/upload`, {
            method: 'POST', body: fd
        });
        if (!res.ok) throw new Error('فشل الرفع');
        const data = await res.json();
        prog.innerHTML = '<p style="color:#4caf50;">✅ تم الرفع</p>';
        return data.secure_url;
    } catch (e) {
        prog.innerHTML = `<p style="color:#f44336;">❌ ${e.message}</p>`;
        return new Promise((res) => {
            const r = new FileReader();
            r.onload = (ev) => res(ev.target.result);
            r.readAsDataURL(file);
        });
    }
}

async function handleImageUpload(e) {
    const file = e.target.files[0];
    if (!file) return;
    if (file.size > 10*1024*1024) {
        showToast('⚠️ الحد الأقصى 10MB', 'error');
        return;
    }
    
    const reader = new FileReader();
    reader.onload = (ev) => {
        document.getElementById('imagePreview').innerHTML = `<img src="${ev.target.result}">`;
    };
    reader.readAsDataURL(file);
    
    const url = await uploadToCloudinary(file);
    document.getElementById('productImage').value = url;
    if (url.startsWith('http')) {
        document.getElementById('imagePreview').innerHTML = `<img src="${url}">`;
        showToast('✅ تم رفع الصورة', 'success');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const area = document.getElementById('uploadArea');
    if (area) {
        ['dragenter', 'dragover'].forEach(ev => area.addEventListener(ev, (e) => {
            e.preventDefault(); area.classList.add('highlight');
        }));
        ['dragleave', 'drop'].forEach(ev => area.addEventListener(ev, (e) => {
            e.preventDefault(); area.classList.remove('highlight');
        }));
        area.addEventListener('drop', (e) => {
            const f = e.dataTransfer.files[0];
            if (f?.type.startsWith('image/')) {
                const inp = document.getElementById('imageUpload');
                const dt = new DataTransfer();
                dt.items.add(f);
                inp.files = dt.files;
                handleImageUpload({ target: inp });
            }
        });
    }
    
    const form = document.getElementById('productForm');
    if (form) {
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            const name = document.getElementById('productName').value.trim();
            const price = parseFloat(document.getElementById('productPrice').value);
            const category = document.getElementById('productCategory').value;
            const description = document.getElementById('productDescription').value.trim();
            const image = document.getElementById('productImage').value;
            
            if (!name || !price || !category || !description || !image) {
                showToast('⚠️ ملء الحقول', 'error'); return;
            }
            
            products.push({ id: Date.now(), name, price, category, description, image, badge: 'جديد' });
            saveProducts();
            displayProducts();
            resetAdminForm();
            showToast('✅ تمت الإضافة', 'success');
        });
    }
    
    const pwd = document.getElementById('adminPasswordInput');
    if (pwd) pwd.addEventListener('keypress', (e) => { if (e.key === 'Enter') verifyPin(); });
});
