from django.contrib import admin
from .models import Tenant, Complaint, Payment, NoticePeriod

admin.site.register(Tenant)
admin.site.register(Complaint)
admin.site.register(Payment)
admin.site.register(NoticePeriod)
