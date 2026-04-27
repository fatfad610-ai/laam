document.addEventListener('DOMContentLoaded', () => {
    // Check if username is set
    if (!localStorage.getItem('username')) {
        let name = prompt('مرحباً بك في مقهى منجم بوخضرة! يرجى إدخال اسمك للبدء:');
        if (!name || name.trim() === '') {
            name = 'عضو_' + Math.floor(Math.random() * 1000);
        }
        localStorage.setItem('username', name.trim());
    }

    // Join Request Button
    const joinBtn = document.getElementById('join-request-btn');
    if (joinBtn) {
        joinBtn.addEventListener('click', () => {
            alert('تم إرسال طلب الانضمام إلى المسؤول. يرجى الانتظار لحين الموافقة.');
            joinBtn.disabled = true;
            joinBtn.innerHTML = '<i class="fas fa-clock"></i> قيد الانتظار...';
            joinBtn.style.backgroundColor = 'var(--surface-light)';
        });
    }

    // Profile & Cover Photo Upload Preview
    const coverUpload = document.getElementById('cover-upload');
    const coverPhoto = document.getElementById('cover-photo');
    if (coverUpload && coverPhoto) {
        coverUpload.addEventListener('change', function(e) {
            if (this.files && this.files[0]) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    coverPhoto.style.backgroundImage = `url(${e.target.result})`;
                }
                reader.readAsDataURL(this.files[0]);
            }
        });
    }

    const avatarUpload = document.getElementById('avatar-upload');
    const profileAvatar = document.getElementById('profile-avatar');
    if (avatarUpload && profileAvatar) {
        avatarUpload.addEventListener('change', function(e) {
            if (this.files && this.files[0]) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    profileAvatar.style.backgroundImage = `url(${e.target.result})`;
                }
                reader.readAsDataURL(this.files[0]);
            }
        });
    }
});
