from rest_framework.routers import DefaultRouter
from .views import SectionViewset, ContextSections, AskView
from django.urls import path,include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

router = DefaultRouter()

router.register('sections',SectionViewset)

urlpatterns = [
    path('',include(router.urls)),
    path('search/',ContextSections.as_view(), name = 'retrieve'),
    path('ask/', AskView.as_view(), name='ask'),
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]

