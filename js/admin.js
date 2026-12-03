// ============================================
// NABAAFASHION - Admin Panel + Cloudinary Upload
// ============================================

const CONFIG = window.NABAA_CONFIG || {
    cloudName: "dnmpmysk6",
    apiKey: "gjm22x_m",
    uploadPreset: "nabaafashion_preset",
    folder: "nabaafashion",
    adminPin: "nabaafashion",
    adminEmail: "nabaafasion98@gmail.com"
};

let uploadedImageUrl = '';

function showAdminLock() {
    document.getElementById('adminLockModal').classList.add('active');
    setTimeout(() => document.getElementById('adminPasswordInput')?.focus(), 100);
}

function closeAdminLock() {
    document.getElementById('adminLockModal').classList.remove('active');
    const input = document.getElementById('adminPasswordInput');
    if (input) input.value = '';
    document.getElementById('pinError').textContent = '';
}

function verifyPin() {
    const input = document.getElementById('adminPasswordInput');
    const entered = input?.value.trim();
    
    if (entered === CONFIG.adminPin) {
        closeAdminLock();
        openAdminPanel();
        showToast('✅ مرحباً بك في لوحة التحكم', 'success');
    } else {
        document.getElementById('pinError').textContent = '❌ رمز الدخول غير صحيح';
        input.value = '';
        input.focus();
    }
}

function openAdminPanel() {
    document.getElementById('adminPanel').classList.add('active');
}

function closeAdminPanel() {
    document.getElementById('adminPanel').classList.remove('active');
}

function resetAdminForm() {
    document.getElementById('productForm').reset();
    uploadedImageUrl = '';
    document.getElementById('imagePreview').innerHTML = '';
    document.getElementById('productImage').value = '';
    document.getElementById('uploadProgress').innerHTML = '';
}

// ☁️ Cloudinary Upload
async function uploadToCloudinary(file) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('upload_preset', CONFIG.uploadPreset);
    formData.append('folder', CONFIG.folder);
    
    const uploadUrl = `https://api.cloudinary.com/v1_1/${CONFIG.cloudName}/image/upload`;
    
    const progressEl = document.getElementById('uploadProgress');
    if (progressEl) progressEl.innerHTML = '<p style="color: var(--gold);">⏳ جاري رفع الصورة إلى Cloudinary...</p>';
    
    try {
        const response = await fetch(uploadUrl, {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error('فشل الرفع - تأكد من إعدادات Cloudinary');
        }
        
        const data = await response.json();
        
        if (progressEl) progressEl.innerHTML = '<p style="color: #4caf50;">✅ تم رفع الصورة بنجاح</p>';
        
        return data.secure_url;
    } catch (error) {
        console.error('Cloudinary upload error:', error);
        if (progressEl) progressEl.innerHTML = `<p style="color: #f44336;">❌ فشل الرفع: ${error.message}</p>`;
        
        // Fallback: Base64 for preview only
        return new Promise((resolve) => {
            const reader = new FileReader();
            reader.onload = (e) => resolve(e.target.result);
            reader.readAsDataURL(file);
        });
    }
}

async function handleImageUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    if (file.size > 10 * 1024 * 1024) {
        showToast('⚠️ حجم الصورة كبير جداً (الحد الأقصى 10MB)', 'error');
        return;
    }
    
    // Show preview first
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById('imagePreview').innerHTML = `
            <img src="${e.target.result}" alt="Preview">
        `;
    };
    reader.readAsDataURL(file);
    
    // Upload to Cloudinary
    const cloudUrl = await uploadToCloudinary(file);
    uploadedImageUrl = cloudUrl;
    document.getElementById('productImage').value = cloudUrl;
    
    if (cloudUrl.startsWith('http')) {
        document.getElementById('imagePreview').innerHTML = `
            <img src="${cloudUrl}" alt="Preview">
        `;
        showToast('✅ تم رفع الصورة بنجاح إلى Cloudinary', 'success');
    }
}

// Drag & Drop
document.addEventListener('DOMContentLoaded', () => {
    const uploadArea = document.getElementById('uploadArea');
    if (uploadArea) {
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('highlight');
        });
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('highlight');
        });
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('highlight');
            const file = e.dataTransfer.files[0];
            if (file && file.type.startsWith('image/')) {
                const input = document.getElementById('imageUpload');
                const dt = new DataTransfer();
                dt.items.add(file);
                input.files = dt.files;
                handleImageUpload({ target: input });
            }
        });
    }
    
    // Product Form Submit
    const productForm = document.getElementById('productForm');
    if (productForm) {
        productForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const name = document.getElementById('productName').value.trim();
            const price = parseFloat(document.getElementById('productPrice').value);
            const category = document.getElementById('productCategory').value;
            const description = document.getElementById('productDescription').value.trim();
            const image = document.getElementById('productImage').value;
            
            if (!name || !price || !category || !description || !image) {
                showToast('⚠️ يرجى ملء جميع الحقول المطلوبة', 'error');
                return;
            }
            
            const newProduct = {
                id: Date.now(),
                name,
                price,
                category,
                description,
                image,
                badge: 'جديد'
            };
            
            products.push(newProduct);
            saveProducts();
            displayProducts();
            resetAdminForm();
            showToast('✅ تمت إضافة المنتج بنجاح', 'success');
        });
    }
    
    // Enter key for PIN
    const passwordInput = document.getElementById('adminPasswordInput');
    if (passwordInput) {
        passwordInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') verifyPin();
        });
    }
});
