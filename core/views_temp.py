from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum, Count, Q, F
from django.utils.translation import gettext_lazy as _

# Temporarily commented out until all models are updated
# from rest_framework import viewsets, permissions
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.response import Response
import json

from decimal import Decimal
from .models import *


# Simple view for testing
def index(request):
    """Simple index view"""
    return HttpResponse("Django is running with SQL Server!")


# Temporarily commented out all views that use old models
# Will be updated after all models are properly migrated

"""
class DashboardView(LoginRequiredMixin, TemplateView):
    # Dashboard view with statistics and charts
    template_name = 'dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Basic statistics - NEEDS UPDATE FOR NEW MODELS
        context['total_partners'] = Partner.objects.count()
        context['total_products'] = Product.objects.filter(is_active=True).count()
        # context['total_orders'] = SalesOrder.objects.count()
        
        return context
"""

# All other views temporarily commented out
# TODO: Update views to use new SQL Server models:
# - Partner instead of Customer/Supplier  
# - New field names (partner_name instead of name, etc.)
# - New primary keys (partner_id instead of id, etc.)
