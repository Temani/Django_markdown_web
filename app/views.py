# app/views.py
from pathlib import Path
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.http import Http404
from .utils import render_markdown_safe  # פונקציה שממירה Markdown ל-HTML (כמו שהגדרנו קודם)
from .models import Post
from .forms import PostForm

BASE = Path(settings.MEDIA_ROOT) / "md"
BASE.mkdir(parents=True, exist_ok=True)

def post_list(request):
    posts = Post.objects.filter(is_published=True).order_by("-created_at")
    return render(request, "client/post_list.html", {"posts": posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    content = post.body_md or ""
    if post.file:
        content = post.file.read().decode("utf-8")
        post.file.seek(0)
    html = render_markdown_safe(content)
    return render(request, "client/post_detail.html", {"post": post, "html": html})

def post_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == "POST":
        if form.is_valid():
            try:
                p = form.save()
            except IntegrityError:
                # ניסיון נוסף: הכרח בניית slug חדש
                form.instance.slug = ""
                p = form.save()
            return redirect("post_detail", slug=p.slug)
        # חשוב להציג שגיאות
    return render(request, "client/post_form.html", {"form": form})

def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        post.delete()
        return redirect("post_list")  # השם של ה־url של הדף הראשי / רשימת פוסטים
    return render(request, "client/post_confirm_delete.html", {"post": post})