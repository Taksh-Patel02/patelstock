from django.db import models
from django.contrib.auth.models import User

class Warehouse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    name = models.CharField(max_length=255)
    short_code = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Location(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    name = models.CharField(max_length=255)
    short_code = models.CharField(max_length=20, blank=True)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='locations')

    def __str__(self):
        return f"{self.warehouse.name} → {self.name}"

class Product(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    CATEGORY_CHOICES = [
        ('furniture', 'Furniture'),
        ('electronics', 'Electronics'),
        ('stationery', 'Stationery'),
        ('raw_material', 'Raw Material'),
        ('other', 'Other'),
    ]
    UOM_CHOICES = [
        ('units', 'Units'),
        ('kg', 'KG'),
        ('liters', 'Liters'),
        ('meters', 'Meters'),
        ('boxes', 'Boxes'),
    ]

    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    unit_of_measure = models.CharField(max_length=20, choices=UOM_CHOICES, default='units')
    cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    stock_on_hand = models.IntegerField(default=0)
    reorder_point = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.sku})"

    @property
    def is_low_stock(self):
        return self.reorder_point > 0 and self.stock_on_hand <= self.reorder_point

class InventoryMove(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    MOVE_TYPES = [
        ('receipt', 'Receipt'),
        ('delivery', 'Delivery'),
        ('internal', 'Internal Transfer'),
        ('adjustment', 'Adjustment'),
    ]
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('waiting', 'Waiting'),
        ('ready', 'Ready'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ]

    reference = models.CharField(max_length=100, unique=True)
    move_type = models.CharField(max_length=20, choices=MOVE_TYPES)
    partner = models.CharField(max_length=255, blank=True)
    source = models.CharField(max_length=255, default='')
    destination = models.CharField(max_length=255, default='')
    schedule_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.reference

    def validate(self):
        if self.status == 'done':
            return
        for line in self.lines.select_related('product'):
            p = line.product
            if self.move_type == 'receipt':
                p.stock_on_hand += int(line.quantity)
            elif self.move_type == 'delivery':
                p.stock_on_hand = max(0, p.stock_on_hand - int(line.quantity))
            elif self.move_type == 'adjustment':
                p.stock_on_hand = int(line.quantity)
            p.save()
        self.status = 'done'
        self.save()

class MoveLine(models.Model):
    move = models.ForeignKey(InventoryMove, on_delete=models.CASCADE, related_name='lines')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=12, decimal_places=2, default=1)

    def __str__(self):
        return f"{self.move.reference} - {self.product.name} x{self.quantity}"
