from rest_framework import serializers
from .models import ContactMessage, Service, Product


class ServiceSerializer(serializers.ModelSerializer):
    tags = serializers.SerializerMethodField()

    class Meta:
        model = Service
        fields = ["id", "title", "description", "image_url", "tags", "accent"]

    def get_tags(self, obj):
        return [t.strip() for t in obj.tags.split(",") if t.strip()]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "category", "title", "description", "kind"]


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["name", "company", "phone", "topic", "message"]

    def validate_phone(self, value):
        value = value.strip()
        if len(value) < 7:
            raise serializers.ValidationError("لطفاً شماره تماس معتبر وارد کنید.")
        return value
