from django.contrib import admin
from .models import (
    Salon, SubscriptionPlan, Subscription, Client, Service,
    EmployeeProfile, Appointment, Payment, CashRegisterDay,
    CashTransaction, Expense, Product, StockMovement,
    Promotion, LoyaltyAccount, LoyaltyTransaction, Review, Notification,
)

@admin.register(Salon)
class SalonAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner_name', 'plan', 'subscription_status', 'is_active', 'created_at']
    list_filter = ['plan', 'subscription_status', 'is_active']
    search_fields = ['name', 'owner_name', 'email']

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'phone', 'salon', 'is_vip', 'created_at']
    list_filter = ['salon', 'is_vip', 'source']
    search_fields = ['first_name', 'last_name', 'phone', 'email']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['client', 'service', 'employee', 'date', 'status', 'salon']
    list_filter = ['salon', 'status', 'date']
    search_fields = ['client__first_name', 'client__last_name', 'service__name']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['client', 'amount', 'payment_method', 'date', 'salon']
    list_filter = ['salon', 'payment_method', 'date']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'current_stock', 'minimum_stock', 'salon']
    list_filter = ['salon', 'status']
    search_fields = ['name', 'sku']

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'is_read', 'salon', 'created_at']
    list_filter = ['salon', 'type', 'is_read']

admin.site.register(SubscriptionPlan)
admin.site.register(Subscription)
admin.site.register(Service)
admin.site.register(EmployeeProfile)
admin.site.register(CashRegisterDay)
admin.site.register(CashTransaction)
admin.site.register(Expense)
admin.site.register(StockMovement)
admin.site.register(Promotion)
admin.site.register(LoyaltyAccount)
admin.site.register(LoyaltyTransaction)
admin.site.register(Review)
