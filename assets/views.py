import csv
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import ListView, DetailView

from .models import Asset
from .forms import MaintenanceLogForm


# Part 1: Pagination
class AssetListView(ListView):
    model = Asset
    template_name = "assets/asset_list.html"
    context_object_name = "assets"
    paginate_by = 5


# Detail page (shows maintenance history)
class AssetDetailView(DetailView):
    model = Asset
    template_name = "assets/asset_detail.html"
    context_object_name = "asset"


# Part 2: Add maintenance record (UI)
def add_maintenance_record(request, pk):
    asset = get_object_or_404(Asset, pk=pk)

    if request.method == "POST":
        form = MaintenanceLogForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.asset = asset
            log.save()
            return redirect("asset_detail", pk=asset.pk)
    else:
        form = MaintenanceLogForm()

    return render(request, "assets/add_maintenance.html", {"asset": asset, "form": form})


# Part 3: CSV Export
def export_assets_csv(request):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="asset_report.csv"'

    writer = csv.writer(response)
    writer.writerow(["Asset Name", "Type", "Cost", "Assigned User"])

    for asset in Asset.objects.all():
        writer.writerow([
            asset.name,
            asset.asset_type,
            asset.cost,
            asset.assigned_to.username if asset.assigned_to else "Unassigned"
        ])

    return response