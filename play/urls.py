from django.urls import path
from .views import index,about,detal,manager,ProductCreateView,ProductUpdateView,ProductDeleteView
urlpatterns = [
    path('', index, name='index'),
path('about/', about, name='about'),
path('contact/', about, name='contact'),
path('product/', about, name='product'),
path('video/', about, name='video'),
path('remot/', about, name='remot'),
    path('detal/<int:id>/', detal, name='detal'),
    path('manager/<int:id>/', manager, name='manager'),
    path('product-create/', ProductCreateView.as_view(), name='product-create'),
    path('product-update/<int:pk>/', ProductUpdateView.as_view(), name='product-update'),
    path('product-delete/<int:pk>/', ProductDeleteView.as_view(), name='product-delete'),
]