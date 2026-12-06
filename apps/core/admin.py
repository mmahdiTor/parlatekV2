from django.contrib import admin
from .models import ContactMessage, Product, Service


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "phone", "topic", "created_at", "is_reviewed")
    list_filter = ("topic", "is_reviewed", "created_at")
    search_fields = ("name", "company", "phone", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_reviewed",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "accent", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "kind", "order", "is_active")
    list_editable = ("order", "is_active")
