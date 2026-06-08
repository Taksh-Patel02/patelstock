from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q, F
from .models import Warehouse, Location, Product, InventoryMove, MoveLine
from .serializers import (
    WarehouseSerializer, LocationSerializer, ProductSerializer,
    InventoryMoveSerializer, MoveLineSerializer
)

class WarehouseViewSet(viewsets.ModelViewSet):
    queryset = Warehouse.objects.all().order_by('-created_at')
    serializer_class = WarehouseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Warehouse.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all().select_related('warehouse')
    serializer_class = LocationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Location.objects.filter(user=self.request.user).select_related('warehouse')
        wh = self.request.query_params.get('warehouse')
        if wh:
            qs = qs.filter(warehouse_id=wh)
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('name')
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Product.objects.filter(user=self.request.user).order_by('name')
        search = self.request.query_params.get('search')
        if search:
            qs = qs.filter(Q(name__icontains=search) | Q(sku__icontains=search))
        low = self.request.query_params.get('low_stock')
        if low == 'true':
            qs = qs.filter(reorder_point__gt=0, stock_on_hand__lte=F('reorder_point'))
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class InventoryMoveViewSet(viewsets.ModelViewSet):
    queryset = InventoryMove.objects.all().prefetch_related('lines__product').order_by('-created_at')
    serializer_class = InventoryMoveSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = InventoryMove.objects.filter(user=self.request.user).prefetch_related('lines__product').order_by('-created_at')
        move_type = self.request.query_params.get('type')
        if move_type:
            qs = qs.filter(move_type=move_type)
        st = self.request.query_params.get('status')
        if st:
            qs = qs.filter(status=st)
        search = self.request.query_params.get('search')
        if search:
            qs = qs.filter(Q(reference__icontains=search) | Q(partner__icontains=search))
        return qs

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        lines_data = request.data.pop('lines', [])
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        move = serializer.save(user=request.user)
        for line in lines_data:
            MoveLine.objects.create(move=move, **line)
        return Response(InventoryMoveSerializer(move).data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        move = self.get_object()
        if move.status == 'done':
            return Response({'error': 'Already validated'}, status=400)
        if move.status == 'cancelled':
            return Response({'error': 'Cannot validate cancelled move'}, status=400)
        if not move.lines.exists():
            return Response({'error': 'No line items found'}, status=400)
        move.validate()
        return Response(InventoryMoveSerializer(move).data)

    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        move = self.get_object()
        if move.status == 'done':
            return Response({'error': 'Cannot cancel validated move'}, status=400)
        move.status = 'cancelled'
        move.save()
        return Response(InventoryMoveSerializer(move).data)

    @action(detail=False, methods=['get'])
    def dashboard_stats(self, request):
        from django.utils import timezone
        user = request.user
        pending_receipts = InventoryMove.objects.filter(user=user, move_type='receipt', status__in=['draft','waiting','ready']).count()
        pending_deliveries = InventoryMove.objects.filter(user=user, move_type='delivery', status__in=['draft','waiting','ready']).count()
        total_products = Product.objects.filter(user=user).count()
        low_stock = Product.objects.filter(user=user, reorder_point__gt=0, stock_on_hand__lte=F('reorder_point')).count()
        out_of_stock = Product.objects.filter(user=user, stock_on_hand=0).count()
        return Response({
            'pending_receipts': pending_receipts,
            'pending_deliveries': pending_deliveries,
            'total_products': total_products,
            'low_stock_count': low_stock,
            'out_of_stock_count': out_of_stock,
        })

class MoveLineViewSet(viewsets.ModelViewSet):
    queryset = MoveLine.objects.all()
    serializer_class = MoveLineSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return MoveLine.objects.filter(move__user=self.request.user)
