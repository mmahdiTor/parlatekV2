from rest_framework.decorators import api_view
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response

from .models import ContactMessage, Product, Service
from .serializers import ContactMessageSerializer, ProductSerializer, ServiceSerializer


@api_view(["GET"])
def content(request):
    """همه محتوای صفحه اصلی در یک درخواست."""
    return Response({
        "services": ServiceSerializer(Service.objects.filter(is_active=True), many=True).data,
        "products": ProductSerializer(Product.objects.filter(is_active=True), many=True).data,
        "topics": [{"value": v, "label": l} for v, l in ContactMessage.TOPIC_CHOICES],
    })


class ContactCreateView(CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
