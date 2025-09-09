from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import book_list, add_book, BookSearchViewSet

router = DefaultRouter()
router.register(r'books', BookSearchViewSet, basename='book')

urlpatterns = [
    path('', book_list, name='book_list'),
    path('add/', add_book, name='add_book'),
    path('api/', include(router.urls)),
]