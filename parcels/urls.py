from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('parcels/staff/', views.staff_parcels_list, name='staff_parcels_list'),
    path('parcels/staff/<str:tracking_number>/', views.staff_parcel_detail, name='staff_parcel_detail'),

    path('parcels/my/', views.client_parcels_list, name='client_parcels_list'),
    path('parcels/create/', views.client_parcel_create, name='client_parcel_create'),
    path('parcels/<str:tracking_number>/', views.client_parcel_detail, name='client_parcel_detail'),
]
