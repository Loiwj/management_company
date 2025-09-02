from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    # Redirect root to admin for now
    path('', RedirectView.as_view(url='/admin/', permanent=False), name='index'),
    
    # Simple test view
    path('test/', views.index, name='test'),
    
    # TODO: Add other views after models are fully migrated
    # path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    # path('reports/', views.reports_view, name='reports'),
]

# TODO: Re-enable API router after ViewSets are updated
# from rest_framework.routers import DefaultRouter
# router = DefaultRouter()
# router.register(r'partners', views.PartnerViewSet)
# router.register(r'products', views.ProductViewSet)
# urlpatterns += [
#     path('api/', include(router.urls)),
# ]
