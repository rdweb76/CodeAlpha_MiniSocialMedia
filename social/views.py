
from django.shortcuts import render, redirect , get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .models import Post , Profile, Follow , Like , Comment
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse




def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    messages.get_messages(request).used = True
    return redirect('home')



def home(request):
    posts = Post.objects.select_related('user').all().order_by('-created_at')

    for post in posts:
        post.author_profile, created = Profile.objects.get_or_create(
            user=post.user
        )

    return render(request, 'home.html', {
        'posts': posts
    })



@login_required(login_url='login')
def create_post(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        image = request.FILES.get('image')
        video = request.FILES.get('video')

        if image and video:
            messages.error(
                request,
                'Please upload either a photo or a video, not both.'
            )
            return redirect('create_post')

        if not content and not image and not video:
            messages.error(
                request,
                'Please add text, photo or video.'
            )
            return redirect('create_post')

        Post.objects.create(
            user=request.user,
            title=title,
            content=content,
            image=image,
            video=video
        )

        messages.success(request, 'Post created successfully.')
        return redirect('home')

    return render(request, 'create_post.html')

@login_required(login_url='login')
def profile_view(request, username=None):

    if username:
        profile_user = get_object_or_404(User, username=username)
    else:
        profile_user = request.user

    profile, created = Profile.objects.get_or_create(
        user=profile_user
    )

    if request.method == 'POST' and profile_user == request.user:

        profile.full_name = request.POST.get('full_name', '').strip()
        profile.bio = request.POST.get('bio', '').strip()

        if request.FILES.get('profile_image'):
            profile.profile_image = request.FILES['profile_image']

        profile.save()

        messages.success(request, 'Profile updated successfully.')
        return redirect('profile')

    posts = Post.objects.filter(
        user=profile_user
    ).order_by('-created_at')

    is_following = Follow.objects.filter(
        follower=request.user,
        following=profile_user
    ).exists()

    return render(request, 'profile.html', {
        'profile': profile,
        'profile_user': profile_user,
        'posts': posts,
        'is_following': is_following,
        'followers_count': profile_user.followers.count(),
        'following_count': profile_user.following.count(),
        'is_own_profile': profile_user == request.user,
    })


@login_required(login_url='login')
@require_POST
def follow_user(request, username):

    target_user = get_object_or_404(User, username=username)

    if target_user != request.user:

        follow, created = Follow.objects.get_or_create(
            follower=request.user,
            following=target_user
        )

        if not created:
            follow.delete()

    return redirect('user_profile', username=target_user.username)

@login_required(login_url='login')
@require_POST
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():
        like.delete()
        liked = False
    else:
        Like.objects.create(
            user=request.user,
            post=post
        )
        liked = True

    return JsonResponse({
        'liked': liked,
        'like_count': post.likes.count()
    })

@login_required(login_url='login')
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    content = request.POST.get('content', '').strip()

    if not content:
        return JsonResponse({
            'success': False,
            'message': 'Comment cannot be empty.'
        }, status=400)

    comment = Comment.objects.create(
        user=request.user,
        post=post,
        content=content
    )

    return JsonResponse({
        'success': True,
        'username': comment.user.username,
        'content': comment.content,
        'comment_count': post.comments.count(),
    })