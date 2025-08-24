# app/views.py
from pathlib import Path
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.http import Http404
from .utils import render_markdown_safe  # פונקציה שממירה Markdown ל-HTML (כמו שהגדרנו קודם)

BASE = Path(settings.MEDIA_ROOT) / "md"
BASE.mkdir(parents=True, exist_ok=True)

def homePage(request):
    """רשימת כל קבצי ה-Markdown שמורים ב-media/md"""
    files = sorted(p.name for p in BASE.glob("*.md"))
    q = request.GET.get("q", "").strip()
    if q:
        files = [f for f in files if q.lower() in f.lower()]
    return render(request, "client/homePage.html", {"files": files, "q": q})

@staff_member_required
def addFile(request):
    """הוספת פוסט: או כתיבת Markdown ידנית או העלאת קובץ .md"""
    error = None
    if request.method == "POST":
        title = (request.POST.get("title") or "").strip()
        body  = request.POST.get("body") or ""
        fobj  = request.FILES.get("file")

        if not title:
            error = "חובה למלא כותרת (משמשת כשם הקובץ)."
        elif not body and not fobj:
            error = "הזן טקסט Markdown או העלה קובץ .md."
        else:
            dest = BASE / f"{title}.md"
            # אם קיים כבר – אפשר להחליט האם לדרוס או להחזיר שגיאה
            # כאן נדרוס:
            if fobj:
                dest.write_bytes(fobj.read())
            else:
                dest.write_text(body, encoding="utf-8")
            return redirect("view_file", name=dest.name)

    return render(request, "client/addFile.html", {"error": error})

def view_file(request, name: str):
    """תצוגת קובץ יחיד – מרנדר Markdown ל-HTML בטוח"""
    path = BASE / name
    if not (path.is_file() and path.suffix.lower() == ".md"):
        raise Http404("קובץ לא נמצא")
    text = path.read_text(encoding="utf-8")
    html = render_markdown_safe(text)
    return render(request, "client/view_file.html", {"name": name, "html": html})
