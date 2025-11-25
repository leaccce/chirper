from django.shortcuts import render
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from .models import Post
from .forms import PostForm
from loginsignup.forms import CustomUserCreationForm
from django.contrib.auth.forms import AuthenticationForm

@login_required
@never_cache
def feed_page(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('feed_page')
        else:
            messages.error(request, "There was an error with your post. Please try again.")
    else:
        form = PostForm()

    posts = Post.objects.all()
    context = {
        'form': form,
        'posts': posts
    }
    return render(request, 'feed.html', context)

def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('login_signup')

@login_required
@never_cache
def profile_page(request):
    user_posts = Post.objects.filter(user=request.user)
    context = {
        'posts': user_posts
    }
    return render(request, 'profile.html', context)
