from django.http import JsonResponse
from .models import Tenant, Complaint, Payment, NoticePeriod

def owner_dashboard(request):
    data = {
        "total_tenants": Tenant.objects.count(),
        "active_complaints": Complaint.objects.filter(status="open").count(),
        "payments_this_month": Payment.objects.count(),
        "active_notices": NoticePeriod.objects.filter(is_vacated=False).count(),
    }
    return JsonResponse(data)
