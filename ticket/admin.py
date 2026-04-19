from django.contrib import admin

# Register your models here.


from .models import User, Ticket, TicketAssignment, TicketResponse, SLAPolicy

admin.site.register(User)
admin.site.register(Ticket)
admin.site.register(TicketAssignment)
admin.site.register(TicketResponse)
admin.site.register(SLAPolicy)
