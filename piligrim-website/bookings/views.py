from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import DarshanSlot, Booking
import qrcode
from io import BytesIO
from django.core.files import File
from django.utils import timezone

@login_required
def book_darshan(request, slot_id):
    slot = get_object_or_404(DarshanSlot, id=slot_id)
    
    # Requirement Check: User already has a booking for this slot?
    if Booking.objects.filter(user=request.user, slot=slot, status='VALID').exists():
        messages.error(request, "You already have an active booking for this slot.")
        return redirect('temple_detail', pk=slot.temple.id)

    if slot.available_tickets() <= 0:
        messages.error(request, "This slot is fully booked. Please try another.")
        return redirect('temple_detail', pk=slot.temple.id)

    if request.method == 'POST':
        # Create Booking
        booking = Booking.objects.create(user=request.user, slot=slot)
        
        # Update Slot Capacity
        slot.reserved_count += 1
        slot.save()

        # Generate QR Code (F.4 & E.1)
        # Content: Unique Booking ID
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(str(booking.booking_id))
        qr.make(fit=True)
        img = qr.make_image(fill='black', back_color='white')
        
        fname = f'qr-{booking.booking_id}.png'
        buffer = BytesIO()
        img.save(buffer, 'PNG')
        booking.qr_code.save(fname, File(buffer), save=True)

        messages.success(request, "Darshan booked successfully! Your QR code is ready.")
        return redirect('booking_confirmation', booking_id=booking.booking_id)

    return render(request, 'bookings/book_confirm.html', {'slot': slot})

@login_required
def booking_confirmation(request, booking_id):
    booking = get_object_or_404(Booking, booking_id=booking_id, user=request.user)
    return render(request, 'bookings/booking_confirmation.html', {'booking': booking})


@login_required
def my_bookings(request):
    # Requirement D.7: Booking history
    bookings = Booking.objects.filter(user=request.user).order_by('-slot__date')
    return render(request, 'bookings/history.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    # Requirement D.8: Cancel booking before cutoff
    booking = get_object_or_404(Booking, booking_id=booking_id, user=request.user)
    
    # Simple logic: Cancel allowed only if Darshan date is in the future
    if booking.slot.date > timezone.now().date():
        booking.status = 'CANCELLED'
        booking.save()
        
        # Free up the slot capacity
        booking.slot.reserved_count -= 1
        booking.slot.save()
        
        messages.success(request, "Your Darshan booking has been successfully cancelled.")
    else:
        messages.error(request, "Cancellations are not allowed on or after the Darshan date.")
        
    return redirect('my_bookings')