from django.db import models

class Tenant(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    room_number = models.CharField(max_length=10)
    rent_amount = models.DecimalField(max_digits=8, decimal_places=2)
    deposit_amount = models.DecimalField(max_digits=8, decimal_places=2)
    join_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class Complaint(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='open'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.status}"





class Payment(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    month = models.CharField(max_length=20)
    paid_on = models.DateField(auto_now_add=True)
    is_paid = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.tenant.name} - {self.month}"




class NoticePeriod(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    notice_date = models.DateField()
    vacate_date = models.DateField()
    is_vacated = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.tenant.name} - Vacate on {self.vacate_date}"
