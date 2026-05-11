from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm, PostForm
from .models import Post, Category
from django.db.models import Q

def home(request):
    # Search and Filter Logic
    query = request.GET.get('q')
    category_id = request.GET.get('category')
    
    posts = Post.objects.filter(status='approved')
    
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))
    
    if category_id:
        posts = posts.filter(category_id=category_id)
        
    posts = posts.order_by('-created_at')
    categories = Category.objects.all()
    
    return render(request, 'posts/home.html', {
        'posts': posts, 
        'categories': categories,
        'selected_category': int(category_id) if category_id else None
    })

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'posts/register.html', {'form': form})

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.status = 'pending'
            post.save()
            messages.info(request, 'Your post has been submitted and is pending review.')
            return redirect('my_posts') # Redirect to see the pending post
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})

# --- NEW: User's Own Posts (Shows Pending/Approved properly) ---
@login_required
def my_posts(request):
    user_posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'posts/my_posts.html', {'posts': user_posts})

# --- NEW: Profile Page ---
@login_required
def profile(request):
    return render(request, 'posts/profile.html')

# --- Editor Approval Views ---
@login_required
def editor_approval(request):
    if not request.user.is_staff:
        messages.error(request, 'Access denied. Only editors can access this page.')
        return redirect('home')
    
    pending_posts = Post.objects.filter(status='pending').order_by('-created_at')
    return render(request, 'posts/editor_approval.html', {'posts': pending_posts})

@login_required
def approve_post(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    post = get_object_or_404(Post, pk=pk)
    post.status = 'approved'
    post.save()
    messages.success(request, f'Post "{post.title}" has been approved.')
    return redirect('editor_approval')

@login_required
def reject_post(request, pk):
    if not request.user.is_staff:
        return redirect('home')
    post = get_object_or_404(Post, pk=pk)
    post.status = 'rejected'
    post.save()
    messages.warning(request, f'Post "{post.title}" has been rejected.')
    return redirect('editor_approval')
