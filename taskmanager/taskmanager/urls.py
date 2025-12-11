from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from api.views import (
    TaskViewSet,
    RegisterAPI,
    signup_page,
    login_page,
    dashboard,
    logout_page,
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

router = routers.DefaultRouter()
router.register(r"api/tasks", TaskViewSet, basename="task")

urlpatterns = [
    path("admin/", admin.site.urls),
    # HTML pages
    path("signup/", signup_page, name="signup"),
    path("login/", login_page, name="login"),
    path("dashboard/", dashboard, name="dashboard"),
    path("logout/", logout_page, name="logout"),
    # API endpoints
    path("", include(router.urls)),
    # Auth APIs
    path("api/auth/register/", RegisterAPI.as_view(), name="api_register"),
    path(
        "api/auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"
    ),  # POST username+password -> access+refresh
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
