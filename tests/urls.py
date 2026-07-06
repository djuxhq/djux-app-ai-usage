from django.urls import include, path


urlpatterns = [
    path("api/ai-usage/", include("ai_usage.urls")),
]
