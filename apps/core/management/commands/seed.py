from django.core.management.base import BaseCommand
from apps.core.models import Product, Service


class Command(BaseCommand):
    help = "محتوای اولیه سایت را وارد می‌کند (خدمات و محصولات)"

    def handle(self, *args, **opts):
        Service.objects.all().delete()
        Product.objects.all().delete()
        Service.objects.bulk_create([
            Service(order=1, accent="blue", title="الکترونیک و طراحی PCB",
                    description="طراحی مدار و بردهای الکترونیکی، توسعه سخت‌افزار، نمونه‌سازی و مونتاژ متناسب با نیاز پروژه.",
                    image_url="https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&w=1100&q=85",
                    tags="PCB DESIGN,HARDWARE,PROTOTYPING"),
            Service(order=2, accent="green", title="باتری و سامانه‌های انرژی",
                    description="راهکارهای مدیریت باتری، شارژر، UPS و تجهیزات مرتبط با ذخیره‌سازی و انرژی خورشیدی.",
                    image_url="https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?auto=format&fit=crop&w=1100&q=85",
                    tags="BMS,BATTERY,SOLAR"),
        ])
        Product.objects.bulk_create([
            Product(order=1, kind="pcb", category="ELECTRONICS", title="بردها و ماژول‌های الکترونیکی", description="طراحی و ساخت متناسب با کاربرد"),
            Product(order=2, kind="battery", category="BATTERY SYSTEMS", title="تجهیزات مدیریت باتری", description="راهکارهای پایش و مدیریت باتری"),
            Product(order=3, kind="power", category="POWER & SOLAR", title="شارژر و تجهیزات انرژی", description="تجهیزات شارژ و تبدیل انرژی"),
        ])
        self.stdout.write(self.style.SUCCESS("seed انجام شد"))
