from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('producto/', views.getProductoAleatorio),
    path('productos/', views.get_productos),
    path('token/', TokenObtainPairView.as_view()),
]