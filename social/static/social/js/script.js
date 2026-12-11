// Menu Toggle
const menuToggle = document.getElementById('menu-toggle');
const sideMenu = document.getElementById('side-menu');

if (menuToggle && sideMenu) {
    menuToggle.addEventListener('click', function () {
        sideMenu.classList.toggle('show');
    });
}


// Read More / Read Less
document.querySelectorAll('.read-more-btn').forEach(function(button) {
    button.addEventListener('click', function() {

        const description = button.previousElementSibling;

        description.classList.toggle('expanded');

        if (description.classList.contains('expanded')) {
            button.textContent = 'Read less';
        } else {
            button.textContent = '... Read more';
        }

    });
});

// Like / Unlike without page refresh
document.querySelectorAll('.like-emoji').forEach(function(emoji) {

    emoji.addEventListener('click', function() {

        const url = emoji.dataset.url;
        const csrfToken = document.querySelector(
            '[name=csrfmiddlewaretoken]'
        ).value;

        fetch(url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken,
                'X-Requested-With': 'XMLHttpRequest'
            }
        })
        .then(response => response.json())
        .then(data => {

            emoji.dataset.liked = data.liked;

            emoji.textContent = data.liked ? '❤️' : '🤍';

            emoji.nextElementSibling.textContent =
                data.like_count + ' Likes';

        })
        .catch(error => {
            console.error('Like error:', error);
        });

    });

});

// Show / Hide Comments
document.querySelectorAll('.comment-toggle').forEach(function(toggle) {

    toggle.addEventListener('click', function() {

        const postDetails = toggle.closest('.post-details');
        const commentContent = postDetails.querySelector('.comment-content');

        commentContent.hidden = !commentContent.hidden;

    });

    toggle.addEventListener('keydown', function(event) {

        if (event.key === 'Enter' || event.key === ' ') {

            event.preventDefault();
            toggle.click();

        }

    });

});

// Add Comment Without Page Refresh
document.querySelectorAll('.comment-form').forEach(function(form) {

    form.addEventListener('submit', function(event) {

        event.preventDefault();

        const input = form.querySelector('input[name="content"]');
        const content = input.value.trim();

        if (!content) return;

        fetch(form.action, {
            method: 'POST',
            headers: {
                'X-CSRFToken': form.querySelector(
                    '[name=csrfmiddlewaretoken]'
                ).value
            },
            body: new FormData(form)
        })

        .then(response => response.json())

        .then(data => {

            if (!data.success) return;

            const section = form.closest('.comment-section');
            const commentsList = section.querySelector('.all-comments');
            const count = section.querySelector('.comment-count');

            const noComments = commentsList.querySelector('.no-comments');

            if (noComments) {
                noComments.remove();
            }

            const comment = document.createElement('div');
            comment.className = 'comment-item';

            const username = document.createElement('strong');
            username.textContent = data.username;

            const message = document.createElement('span');
            message.textContent = data.content;

            comment.appendChild(username);
            comment.appendChild(message);

            commentsList.appendChild(comment);

            count.textContent = data.comment_count;

            input.value = '';

        })

        .catch(error => {
            console.error('Comment error:', error);
        });

    });

});