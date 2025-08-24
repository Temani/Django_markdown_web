# app/utils.py
import markdown as md
import bleach

ALLOWED_TAGS = set(bleach.sanitizer.ALLOWED_TAGS) | {
    "p","pre","code","h1","h2","h3","h4","h5","h6",
    "table","thead","tbody","tr","th","td","hr","blockquote"
}
ALLOWED_ATTRS = {"*": ["class"], "a": ["href", "title", "rel", "target"], "img": ["src", "alt"]}

def render_markdown_safe(text: str) -> str:
    html = md.markdown(text or "", extensions=["fenced_code", "tables", "toc", "codehilite"])
    return bleach.clean(html, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=True)
