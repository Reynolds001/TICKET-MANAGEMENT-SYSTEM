from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from ticket.views import TicketViewSet, UserViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Router for tickets and users
router = DefaultRouter()
router.register("tickets", TicketViewSet)
router.register("users", UserViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    
    #V1
    path("api/v1/", include(router.urls)),  # all API endpoints

    #JWT
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
