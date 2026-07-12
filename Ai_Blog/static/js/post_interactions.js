// static/js/post_interactions.js

// static/js/post_interactions.js
console.log('🔥 post_interactions.js loaded!');


function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

document.addEventListener('DOMContentLoaded', function() {
    const likeButtons = document.querySelectorAll('.like-btn');

    likeButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();

            const slug = this.dataset.slug;
            console.log('Slug:', slug);

            if (!slug) {
                alert('خطا: اسلاگ پست یافت نشد');
                return;
            }

            const icon = this.querySelector('.like-icon');
            const countSpan = this.querySelector('.like-count');
            const csrftoken = getCookie('csrftoken');

            fetch(`/post/${slug}/like/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken,
                    'Content-Type': 'application/json',
                },
                credentials: 'same-origin'
            })
            .then(response => response.json())
            .then(data => {
                console.log('Response:', data);

                if (data.status === 'success') {
                    countSpan.textContent = data.like_count;

                    // ✅ کلاس liked رو به BUTTON اضافه/حذف کن نه icon
                    if (data.liked) {
                        this.classList.add('liked');  // ✅ this = button
                    } else {
                        this.classList.remove('liked');  // ✅ this = button
                    }

                    // انیمیشن
                    icon.style.transform = 'scale(1.2)';
                    setTimeout(() => {
                        icon.style.transform = 'scale(1)';
                    }, 200);
                } else {
                    alert('خطا در ثبت لایک');
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('خطا در ارتباط با سرور');
            });
        });
    });
});
