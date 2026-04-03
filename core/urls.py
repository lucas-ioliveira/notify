from django.contrib import admin
from django.urls import path, include

# swagger
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Notify API",
        default_version="v1",
        description="API documentation for Notify",
        contact=openapi.Contact(email="lucasio2008@gmail.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

path_namespace = "api/v1"

urlpatterns = [
    # Django Admin
    path("admin/", admin.site.urls),
    # Apps
    path(f"{path_namespace}/authentication/", include("authentication.urls")),
    # swagger
    path("swagger<format>/", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path("swagger/",schema_view.with_ui("swagger", cache_timeout=0),name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]


admin.AdminSite.site_header = "Notify"
admin.AdminSite.site_title = "Notify"
admin.AdminSite.index_title = "Administração do Notify"