from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Parcel, ParcelStatusHistory
from .forms import ParcelCreateForm, ParcelStatusUpdateForm
from .decorators import worker_required


def home(request):
    return render(request, 'home.html')


@login_required
def client_parcels_list(request):
    parcels = Parcel.objects.filter(sender=request.user).order_by('-created_at')
    return render(request, 'parcels/client_parcels_list.html', {'parcels': parcels})


@login_required
def client_parcel_create(request):
    if request.method == 'POST':
        form = ParcelCreateForm(request.POST)
        if form.is_valid():
            parcel = form.save(commit=False)
            parcel.sender = request.user
            parcel.price = parcel.calculate_price()
            parcel.save()
            return redirect('client_parcels_list')
    else:
        form = ParcelCreateForm()

    return render(request, 'parcels/parcel_form.html', {'form': form})


@login_required
def client_parcel_detail(request, tracking_number):
    parcel = get_object_or_404(Parcel, tracking_number=tracking_number, sender=request.user)
    history = parcel.status_history.order_by('-changed_at')
    return render(
        request,
        'parcels/client_parcel_detail.html',
        {'parcel': parcel, 'history': history},
    )


@worker_required
def staff_parcels_list(request):
    status = request.GET.get('status')
    if status:
        parcels = Parcel.objects.filter(status=status).order_by('-created_at')
    else:
        parcels = Parcel.objects.all().order_by('-created_at')

    return render(
        request,
        'parcels/staff_parcels_list.html',
        {'parcels': parcels, 'selected_status': status},
    )


@worker_required
def staff_parcel_detail(request, tracking_number):
    parcel = get_object_or_404(Parcel, tracking_number=tracking_number)
    history = parcel.status_history.order_by('-changed_at')

    if request.method == 'POST':
        form = ParcelStatusUpdateForm(request.POST, instance=parcel)
        if form.is_valid():
            old_status = parcel.status
            parcel = form.save()
            ParcelStatusHistory.objects.create(
                parcel=parcel,
                old_status=old_status,
                new_status=parcel.status,
                changed_by=request.user,
            )
            return redirect('staff_parcel_detail', tracking_number=parcel.tracking_number)
    else:
        form = ParcelStatusUpdateForm(instance=parcel)

    return render(
        request,
        'parcels/staff_parcel_detail.html',
        {
            'parcel': parcel,
            'form': form,
            'history': history,
        },
    )
