from rest_framework import viewsets, permissions
from .models import Product, Car
from .serializers import ProductSerializer, CarSerializer
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ProductViewSet(viewsets.ModelViewSet): # ModelViewSet has all it's CRUD operations
    queryset = Product.objects.order_by("-id")
    serializer_class = ProductSerializer
    """
    Pagination is now handled globally via settings.py
    """
    # class PagePagination(PageNumberPagination): #on class level
    #     page_size = 5
    # pagination_class = PagePagination

    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        product = serializer.save()
        # logger.info("A new product has been created: id=%s name=%s", product.id, product.name)
        logger.info(f"Product created: {product}")

    # def create(self, request, *args, **kwargs):
    #     serializer = self.get_serializer(data=request.data)
    #     serializer.is_valid(raise_exception=True)
    #     product = serializer.save()
    #     logger.info("A new product has been created: id=%s name=%s", product.id, product.name)
    #     headers = self.get_success_headers(serializer.data)
    #     return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)


class CarViewSet(viewsets.ModelViewSet):
    queryset = Car.objects.order_by("-id")
    serializer_class = CarSerializer
    permission_classes = [permissions.AllowAny]


    def perform_create(self, serializer):
        car = serializer.save()
        logger.info(f"Car created: {car}")





