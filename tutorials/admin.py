from django.contrib import admin
# Make sure ALL three models are explicitly imported here:
from .models import Tutorial, SoftwareResource, SupportTicket

# Register each model so they display inside your Admin Dashboard rooms
admin.site.register(Tutorial)
admin.site.register(SoftwareResource)
admin.site.register(SupportTicket)