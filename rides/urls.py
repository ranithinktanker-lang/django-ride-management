from django.urls import include, path
from . import views
from .views import DriverViewSet
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register(r'drivers', DriverViewSet)


urlpatterns = [
    # Jab user is app ke default url par aayega, toh ride_list view chalega
    path('', views.ride_list, name='ride_list'),
    path('add/', views.create_ride, name='create_ride'),
    # path('driver/create/', views.create_driver),
    # # path('drivers/', views.get_drivers),
    # path('driver/<int:driver_id>/', views.get_driver),
    # path('driver/<int:driver_id>/update/', views.update_driver),
    # path('driver/<int:driver_id>/delete/', views.delete_driver),
    path('drivers/list/', views.list_drivers, name='driver_list'),
    # path('drivers/serializer/', views.get_drivers_serializer, name='get_drivers_serializer'),
    # path('test_view/', views.test_view, name='test_view'),
    path('set-cookie/', views.set_cookie),
    path('get-cookie/', views.get_cookie),
    path('delete-cookie/', views.delete_cookie),
    path('export-drivers-csv/', views.export_drivers_csv, name='export_drivers_csv'),
    # path('drivers/api/', views.DriverListAPIView.as_view(), name='driver_list_api'),     #rest api
    # path('drivers/<int:driver_id>/api/', views.DriverListAPIView.as_view(), name='driver_list_api'), #rest api with id
    # path('drivers/', views.DriverListAPIView.as_view(), name='driver-list'),
    

    #Authentication views
    path('public-view/', views.public_view, name='public_view'),
    path('private-view/', views.private_view, name='private_view'),



     # 🔥 Automatic API routes
    path('api/', include(router.urls)),
    path('ocr-test/', views.ocr_test, name='ocr_test'),
    path('export_drivers_excel/', views.export_drivers_excel, name='export_drivers_excel'),
    path('export_drivers_csv/', views.export_drivers_csv, name='export_drivers_csv'),
    path('import_drivers/', views.import_drivers, name='import_drivers'),
]