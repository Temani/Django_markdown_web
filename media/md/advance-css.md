# מדריך בסיסי ב־CSS לעיצוב מבנה אתר

## 1. display – שליטה על סוג התצוגה של אלמנט

תכונת ה־`display` ב־CSS קובעת איך אלמנט יוצג בדף. כמה ערכים נפוצים:

* `block` – האלמנט תופס שורה שלמה (כמו `<div>` או `<p>`).
* `inline` – האלמנט נמצא בתוך השורה ואינו שובר שורה (כמו `<span>`).
* `inline-block` – כמו `inline` אך מאפשר לקבוע גובה ורוחב.
* `none` – האלמנט מוסתר לגמרי.
* `flex` – משנה את האלמנט למכולת Flexbox שמסדרת את הילדים באופן גמיש.
* `grid` – משנה את האלמנט למכולת Grid המסדרת ילדים ברשת של שורות ועמודות.

## 2. float – יישור אלמנט לצד

תכונת `float` מאפשרת ליישר אלמנט שמאלה או ימינה כך שהתוכן סביבו יזרום לידו:

* `float: left;` – מציב את האלמנט בצד שמאל.
* `float: right;` – מציב את האלמנט בצד ימין.
* כדי למנוע בעיות עימוד אחרי float, משתמשים לרוב באלמנט עם `clear: both;`

⚠️ כיום ממליצים להשתמש יותר ב־Flex או Grid במקום `float`.

## 3. אתר רספונסיבי – מתכוונן לכל מסך

### media query – תנאים לפי גודל מסך

```css
@media (max-width: 680px) {
  h1 {
    font-size: 2rem;
  }
}
```

הקוד למעלה יפעיל את הסטייל רק במסכים שקטנים מ־680px. ככה אפשר להתאים עיצוב לניידים.

### css flex – סידור אלמנטים באופן גמיש

Flexbox מאפשר סידור אופקי או אנכי של אלמנטים בצורה נוחה.

```css
.container {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

* `justify-content` שולט במרווחים לאורך הציר הראשי.
* `align-items` שולט בציר המשני (לרוב אנכי).

### css grid – רשת שורות ועמודות

Grid מאפשר לבנות פריסה של עמודות ושורות:

```css
.container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}
```

זה מחלק את המיכל ל־2 עמודות שוות ברוחב.

### Bootstrap – מסגרת CSS מוכנה

Bootstrap היא ספריית CSS מוכנה לשימוש מהיר עם עיצוב רספונסיבי:

* מחלקים את העמוד ל־12 עמודות.
* משתמשים במחלקות כמו `row`, `col-md-6`, `container`.
* קיים גם מערכת grid פנימית.

קישור להוספה לקוד:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
```

דוגמה:

```html
<div class="container">
  <div class="row">
    <div class="col-md-6">חצי ראשון</div>
    <div class="col-md-6">חצי שני</div>
  </div>
</div>
```

---

זהו סיכום בסיסי וברור לעקרונות העיקריים בעיצוב מבנה אתר באמצעות CSS. לכל שאלה – אפשר להרחיב!
