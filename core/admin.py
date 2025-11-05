from django.contrib import admin
from .models import Product # import the Product model
from .models import Car 

# Register your models here.
admin.site.register(Product) # register the Product model to make it accessible via the admin interface
admin.site.register(Car) # register the Car model


# Alternatively, you can use the decorator approach to register the model MANUALLY
# @admin.register(Product)
# class ProductAdmin(admin.ModelAdmin):
#     list_display = ('id', 'name', 'price', 'created_at')  # display these fields in the admin list view
