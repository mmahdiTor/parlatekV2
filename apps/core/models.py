from django.db import models


class ContactMessage(models.Model):
    TOPIC_CHOICES = [
        ("electronics", "طراحی و ساخت الکترونیک"),
        ("energy", "باتری و سامانه‌های انرژی"),
        ("product", "تأمین محصول"),
        ("other", "سایر موارد"),
    ]

    name = models.CharField("نام و نام خانوادگی", max_length=120)
    company = models.CharField("نام شرکت", max_length=160, blank=True)
    phone = models.CharField("شماره تماس", max_length=40)
    topic = models.CharField("موضوع درخواست", max_length=30, choices=TOPIC_CHOICES)
    message = models.TextField("شرح نیاز")
    created_at = models.DateTimeField("زمان ثبت", auto_now_add=True)
    is_reviewed = models.BooleanField("بررسی شده", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"{self.name} - {self.get_topic_display()}"


class Service(models.Model):
    COLOR_CHOICES = [("blue", "آبی"), ("green", "سبز")]

    title = models.CharField("عنوان", max_length=120)
    description = models.TextField("توضیح")
    image_url = models.URLField("آدرس تصویر", max_length=500)
    tags = models.CharField("تگ‌ها (با کاما جدا شوند)", max_length=255, blank=True)
    accent = models.CharField("رنگ", max_length=10, choices=COLOR_CHOICES, default="blue")
    order = models.PositiveIntegerField("ترتیب", default=0)
    is_active = models.BooleanField("فعال", default=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "خدمت"
        verbose_name_plural = "خدمات"

    def __str__(self):
        return self.title


class Product(models.Model):
    category = models.CharField("دسته (انگلیسی)", max_length=60)
    title = models.CharField("عنوان", max_length=120)
    description = models.CharField("توضیح کوتاه", max_length=255)
    kind = models.CharField("نوع تصویر", max_length=10,
                            choices=[("pcb", "PCB"), ("battery", "باتری"), ("power", "شارژر")], default="pcb")
    order = models.PositiveIntegerField("ترتیب", default=0)
    is_active = models.BooleanField("فعال", default=True)

    class Meta:
        ordering = ["order"]
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"

    def __str__(self):
        return self.title
