from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Ticket, User
from .serializers import TicketSerializer, UserSerializer
from .permission import IsCustomer, IsAgent, IsAdmin

# ---------- Tickets ----------
class TicketViewSet(ModelViewSet):
    serializer_class = TicketSerializer
    queryset = Ticket.objects.all()

#Permission first
    def get_permissions(self):
        # Role-based access
        role = self.request.user.role
        if role == "customer":
            return [IsAuthenticated(), IsCustomer()]
        if role == "agent":
            return [IsAuthenticated(), IsAgent()]
        if role == "admin":
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]


    #customer to see tickets
    def get_queryset(self):
        # Customers see only their own tickets
        if self.request.user.role == "customer":
            return Ticket.objects.filter(created_by=self.request.user)
        return Ticket.objects.all()  # Agent/Admin see all

#customer can create ticket
    def perform_create(self, serializer):
        # Customer create tickets → set creator automatically
        serializer.save(created_by=self.request.user)

    
    


# ---------- Users ----------
class UserViewSet(ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()

    def get_permissions(self):
        role = self.request.user.role
        # Agent → can view users; Admin → full access
        if role == "agent":
            return [IsAuthenticated(), IsAgent()]
        if role == "admin":
            return [IsAuthenticated(), IsAdmin()]
        return [IsAuthenticated()]
