from django.urls import path
from .views import AssetListView, AssetDetailView, add_maintenance_record, export_assets_csv

urlpatterns = [
    path("", AssetListView.as_view(), name="asset_list"),
    path("assets/<int:pk>/", AssetDetailView.as_view(), name="asset_detail"),
    path("assets/<int:pk>/maintenance/add/", add_maintenance_record, name="add_maintenance"),
    path("assets/export/csv/", export_assets_csv, name="export_assets_csv"),
]