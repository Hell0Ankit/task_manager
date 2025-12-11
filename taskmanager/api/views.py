from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt

from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from django.contrib.auth.models import User

from .models import Task
from .serializers import TaskSerializer, UserRegisterSerializer
from .permissions import IsOwnerOrAdmin
from .forms import SignUpForm, LoginForm


def signup_page(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            u = form.save(commit=False)
            password = form.cleaned_data["password1"]
            u.set_password(password)
            u.save()
            # create tokens
            refresh = RefreshToken.for_user(u)
            # optional: log the user in (session)
            user = authenticate(username=u.username, password=password)
            if user:
                login(request, user)
            # store tokens in session (or you can send to template)
            request.session["access"] = str(refresh.access_token)
            request.session["refresh"] = str(refresh)
            messages.success(request, "Account created and logged in.")
            return redirect("dashboard")
    else:
        form = SignUpForm()
    return render(request, "signup.html", {"form": form})


def login_page(request):
    # shows HTML login form; on successful login creates JWT and stores in session
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)  # session auth
                refresh = RefreshToken.for_user(user)
                request.session["access"] = str(refresh.access_token)
                request.session["refresh"] = str(refresh)
                messages.success(request, "Logged in successfully.")
                return redirect("dashboard")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})


@login_required
def dashboard(request):
    # simple dashboard page that can show token and some links
    access = request.session.get("access")
    refresh = request.session.get("refresh")
    return render(
        request,
        "dashboard.html",
        {"access": access, "refresh": refresh, "user": request.user},
    )


def logout_page(request):
    logout(request)
    messages.info(request, "Logged out.")
    return redirect("login")


# ---------- API Views ----------


class RegisterAPI(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        ser = UserRegisterSerializer(data=request.data)
        if ser.is_valid():
            user = ser.save()
            refresh = RefreshToken.for_user(user)
            return Response(
                {
                    "user": ser.data,
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.groups.filter(name="Admin").exists():
            return Task.objects.all()
        return Task.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
