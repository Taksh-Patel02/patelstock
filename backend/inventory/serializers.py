from rest_framework import serializers
from .models import Warehouse, Location, Product, InventoryMove, MoveLine

class WarehouseSerializer(serializers.ModelSerializer):
    location_count = serializers.SerializerMethodField()
    class Meta:
        model = Warehouse
        fields = '__all__'
    def get_location_count(self, obj):
        return obj.locations.count()

class LocationSerializer(serializers.ModelSerializer):
    warehouse_name = serializers.ReadOnlyField(source='warehouse.name')
    class Meta:
        model = Location
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    is_low_stock = serializers.ReadOnlyField()
    class Meta:
        model = Product
        fields = '__all__'

class MoveLineSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source='product.name')
    product_sku = serializers.ReadOnlyField(source='product.sku')
    class Meta:
        model = MoveLine
        fields = '__all__'

class InventoryMoveSerializer(serializers.ModelSerializer):
    lines = MoveLineSerializer(many=True, read_only=True)
    class Meta:
        model = InventoryMove
        fields = '__all__'
