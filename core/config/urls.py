"""
urls.py — roteamento HTTP da API.

Responsabilidade: mapear URLs para Views.
Views apenas delegam para Services — sem regra de negócio aqui.
"""
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    # Swagger — documentação automática da API
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    # Endpoints de domínio (serão implementados na Etapa 4)
    # path("users/", include("apps.users.urls")),
    # path("accounts/", include("apps.accounts.urls")),
    # path("payments/", include("apps.payments.urls")),
]
