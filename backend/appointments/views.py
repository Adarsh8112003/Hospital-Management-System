from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import transaction
from .models import Availability, Appointment
import requests

EMAIL_SERVICE_URL = "http://localhost:3000/sendEmail"


@api_view(['POST'])
def create_slot(request):

    slot = Availability.objects.create(
        doctor=request.user,
        date=request.data['date'],
        start_time=request.data['start_time'],
        end_time=request.data['end_time']
    )

    return Response({"message":"slot created"})




# patient view slot



@api_view(['GET'])
def view_slots(request):

    slots = Availability.objects.filter(
        is_booked=False
    )

    data = []

    for s in slots:
        data.append({
            "id":s.id,
            "doctor":s.doctor.username,
            "date":s.date,
            "start":s.start_time
        })

    return Response(data)


# BOOK APPOINTMENT

@api_view(['POST'])
def book_slot(request):

    slot_id = request.data['slot_id']

    with transaction.atomic():

        slot = Availability.objects.select_for_update().get(id=slot_id)

        if slot.is_booked:
            return Response({"error":"slot already booked"})

        slot.is_booked = True
        slot.save()

        appt = Appointment.objects.create(
            doctor=slot.doctor,
            patient=request.user,
            slot=slot
        )

    requests.post(EMAIL_SERVICE_URL,json={
        "type":"BOOKING_CONFIRMATION",
        "email":request.user.email
    })

    return Response({"message":"appointment booked"})