# Mini Social Media

A simple Mini Social Media Web Application built using **Python, Django, HTML, CSS, JavaScript, and SQLite**.

This project was developed as part of the CodeAlpha internship project work. It provides basic social media functionality, allowing users to create profiles, share posts, follow other users, like posts, and comment on posts.

---

## 1. Project Overview

Mini Social Media is a basic social networking web application where registered users can:

- Create an account and log in.
- Create and manage their personal profile.
- Upload profile pictures.
- Write posts.
- Share photos and videos.
- View posts from other users.
- Like and unlike posts.
- Follow and unfollow other users.
- Add comments to posts.
- View comments posted by other users.

The application uses Django for backend development and SQLite for database management.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django 5.2.19 | Web framework |
| HTML5 | Website structure |
| CSS3 | Website styling |
| JavaScript | Client-side interactions |
| SQLite | Database |
| Pillow | Image upload and processing |
| Django Authentication | User registration and login |

## 3. Features Implemented

### User Authentication

- User registration.
- User login.
- User logout.
- Automatic login after successful registration.
- Login protection for features that require authentication.

### User Profile

- Display username.
- Display full name.
- Upload and display profile picture.
- Add and update profile bio.
- View follower count.
- View following count.
- Follow and unfollow other users.
- Display user's posts in a grid layout.

### Post Management

- Create a text post.
- Upload an image with a post.
- Upload a video with a post.
- Display posts in the home feed.
- Display post title and description.
- Display post creation date and time.

### Post Media Display

- Home feed posts have a maximum width of approximately 400px on desktop.
- Images and videos maintain their original aspect ratio.
- Media is displayed without cropping.
- Media height adjusts automatically according to its dimensions.
- Profile posts are displayed in a three-column grid.
- Profile media boxes use 150px width and 200px height.

### Like System

- Like a post.
- Unlike a post.
- Display the total number of likes.
- Like and unlike actions work without refreshing the page using JavaScript and AJAX.

### Comment System

- Add comments to posts.
- Display all comments.
- Display the total number of comments.
- Show the latest comment below the post.
- Open and close the comment section by clicking the comment icon.
- Submit comments without refreshing the page using JavaScript and AJAX.

### User Following System

- Follow another user.
- Unfollow a user.
- Display followers count.
- Display following count.

## 4. Database Models

The application uses the following Django models:

### User

Django's built-in User model is used for user authentication and account management.

### Profile

Stores additional user information.

Fields:

- `user` – One-to-One relationship with User.
- `full_name` – User's full name.
- `bio` – User biography.
- `profile_image` – User profile picture.

### Post

Stores posts created by users.

Fields:

- `user` – Foreign Key relationship with User.
- `title` – Post title.
- `content` – Post description or text.
- `image` – Uploaded image.
- `video` – Uploaded video.
- `created_at` – Post creation date and time.

### Like

Stores post likes.

Fields:

- `user` – Foreign Key relationship with User.
- `post` – Foreign Key relationship with Post.

A user can like a particular post only once.

### Follow

Stores user-following relationships.

Fields:

- `follower` – User who follows another user.
- `following` – User being followed.

### Comment

Stores comments added to posts.

Fields:

- `user` – Foreign Key relationship with User.
- `post` – Foreign Key relationship with Post.
- `content` – Comment text.
- `created_at` – Comment creation date and time.

## 5. Database Relationships

The project uses the following relationships:

- User and Profile: One-to-One.
- User and Post: One-to-Many.
- User and Like: One-to-Many.
- Post and Like: One-to-Many.
- User and Follow: Foreign Key relationships.
- Post and Comment: One-to-Many.
- User and Comment: One-to-Many.

Unique constraints are used to prevent duplicate likes and duplicate follow relationships.

## 6. Project Structure

```text
SocialMedia/
│
├── SocialMedia/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── social/
│   ├── migrations/
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── home.html
│   │   ├── create_post.html
│   │   └── profile.html
│   │
│   ├── static/
│   │   └── social/
│   │       ├── css/
│   │       │   ├── common.css
│   │       │   ├── auth.css
│   │       │   ├── home.css
│   │       │   ├── create_post.css
│   │       │   └── profile.css
│   │       │
│   │       └── js/
│   │           └── script.js
│   │
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── media/
│   ├── profiles/
│   ├── posts/
│   │   ├── images/
│   │   └── videos/
│
├── db.sqlite3
├── manage.py
└── README.md
```

## 7. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace the URL with the actual GitHub repository URL.

### Step 2: Open the Project Directory

```bash
cd SocialMedia
```

### Step 3: Create a Virtual Environment

```bash
py -m venv .venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install Django==5.2.19 Pillow
```

### Step 6: Apply Database Migrations

```bash
py manage.py migrate
```

### Step 7: Run the Development Server

```bash
py manage.py runserver
```

Open the following URL in your browser:

http://127.0.0.1:8000/

## 8. Important Configuration

The project uses SQLite as its database.

Media settings in `settings.py`:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

Media files are served during development through the project's URL configuration.

```python
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
```

The `social` application must be added to `INSTALLED_APPS`.

## 9. Learning Outcomes

During the development of this project, the following concepts were practiced:

- Django project and app structure.
- Django Models and ORM.
- Database migrations.
- One-to-One and One-to-Many relationships.
- Django authentication system.
- User registration and login.
- CRUD operations.
- Image and video uploads.
- Django templates and template inheritance.
- Static files and media files.
- Django URL routing.
- Views and request handling.
- CSRF protection.
- JavaScript DOM manipulation.
- Fetch API and AJAX.
- JSON responses.
- Follow, like, and comment functionality.
- Responsive CSS Grid and Flexbox layouts.

## 10. Current Project Status

The following core features have been implemented:

- User registration and login.
- User profiles.
- Profile picture uploads.
- Create text, image, and video posts.
- Home feed.
- Like and unlike functionality.
- Follow and unfollow functionality.
- Comment functionality.
- Latest comment display.
- Profile post grid layout.

## 11. Limitations and Future Improvements

The current version focuses on the basic requirements of a Mini Social Media application.

The following features are not currently implemented:

- Real-time notifications.
- Direct messaging.
- Search users.
- Password reset functionality.
- Post editing and deletion.
- Real-time updates using WebSockets.

These features can be added in future versions.

## 12. Developer

**Name:** Rajat Kushwaha

**Project:** Mini Social Media

**Framework:** Django

**Internship:** CodeAlpha

---

## Conclusion

This project demonstrates the implementation of a basic social media application using Django. It provides practical experience with backend development, database relationships, authentication, file uploads, and asynchronous interactions using JavaScript and AJAX.