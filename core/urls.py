from django.urls import path
from main.views import *

urlpatterns = [
    path('suv/', SuvAPIView.as_view(), name='suv-list-create'),
    path('suv/<int:pk>/', SuvPutDestroyRetrieve.as_view(), name='suv-detail'),

    path('mijoz/', MijozAPIView.as_view(), name='mijoz-list-create'),
    path('mijoz/<int:pk>/', MijozRetrievePutDestroyAPIView.as_view(), name='mijoz-detail'),

    path('buyurtma/', BuyurtmaListCreateAPIView.as_view(), name='buyurtma-list-create'),

    path('admin/', AdminListAPIView.as_view(), name='admin-list'),
    path('admin/<int:pk>/', AdminRetrieveAPIView.as_view(), name='admin-detail'),

    path('haydovchi/', HaydovchiListAPIView.as_view(), name='haydovchi-list'),
    path('haydovchi/<int:pk>/', HaydovchiRetrieveAPIView.as_view(), name='haydovchi-detail'),
]