from django.contrib import admin
from django.urls import path, re_path, include
from django.views.generic import TemplateView
from django.views.static import serve
from django.conf import settings
from rest_framework.routers import DefaultRouter
from accounts.views import login_view, signup_view, logout_view, me_view
from inventory.views import (
    WarehouseViewSet, LocationViewSet, ProductViewSet,
    InventoryMoveViewSet, MoveLineViewSet
)

router = DefaultRouter()
router.register(r'warehouses', WarehouseViewSet)
router.register(r'locations', LocationViewSet)
router.register(r'products', ProductViewSet)
router.register(r'moves', InventoryMoveViewSet)
router.register(r'movelines', MoveLineViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/login/', login_view),
    path('api/signup/', signup_view),
    path('api/logout/', logout_view),
    path('api/me/', me_view),
    path('api/', include(router.urls)),
    path('', TemplateView.as_view(template_name='index.html')),
    path('dashboard.html', TemplateView.as_view(template_name='dashboard.html')),
]

if settings.DEBUG:
    urlpatterns += [
        re_path(r'^(?P<path>.*)$', serve, {
            'document_root': settings.BASE_DIR.parent / 'frontend',
        }),
    ]
