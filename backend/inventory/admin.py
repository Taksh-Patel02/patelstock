from django.contrib import admin
from .models import Warehouse, Location, Product, InventoryMove, MoveLine
admin.site.register(Warehouse)
admin.site.register(Location)
admin.site.register(Product)
admin.site.register(InventoryMove)
admin.site.register(MoveLine)
