# app/admin.py
from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Post
from app.utils import render_markdown_safe

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    search_fields = ("title",)
    list_filter = ("is_published", "created_at")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("preview_html",)

    fieldsets = (
        ("פרטי פוסט", {"fields": ("title", "slug", "is_published")}),
        ("תוכן", {"fields": ("body_md", "file", "preview_html")}),
        ("זמנים", {"fields": ("created_at", "updated_at")}),
    )

    def preview_html(self, obj):
        text = ""
        try:
            if obj.file:
                text = obj.file.read().decode("utf-8"); obj.file.seek(0)
            else:
                text = obj.body_md or ""
        except Exception:
            text = "(שגיאה בקריאת הקובץ)"
        return mark_safe(render_markdown_safe(text) or "<em>—</em>")
    preview_html.short_description = "תצוגה מקדימה"
