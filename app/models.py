from django.db import models
from django.utils.text import slugify
# Create your models here.

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True, allow_unicode=True)
    body_md = models.TextField(blank=True)                 # כתיבה ישירה של Markdown
    file = models.FileField(upload_to="md/", blank=True, null=True)  # העלאת קובץ .md
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def _build_unique_slug(self):
        base = slugify(self.title or "post", allow_unicode=True) or "post"
        slug = base
        i = 2
        while Post.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f"{base}-{i}"
            i += 1
        return slug

    def save(self, *args, **kwargs):
        # אם לא נמסר slug, בנה חדש; אם נמסר אבל ריק/מתנגש – תקן
        if not self.slug:
            self.slug = self._build_unique_slug()
        else:
            norm = slugify(self.slug, allow_unicode=True) or self._build_unique_slug()
            if Post.objects.filter(slug=norm).exclude(pk=self.pk).exists():
                norm = self._build_unique_slug()
            self.slug = norm
        super().save(*args, **kwargs)