from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Appointment
from .forms import AppointmentForm
import stripe
import os
from dotenv import load_dotenv
load_dotenv()

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
def create_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save()  # Save appointment to the database
            payment_intent = create_payment_intent()  # Create Stripe payment intent
            return render(request, 'payment_page.html', {'clientSecret': payment_intent['clientSecret']})
    else:
        form = AppointmentForm()
    return render(request, 'create_appointment.html', {'form': form})

def create_payment_intent():
    intent = stripe.PaymentIntent.create(
        amount=1000,  # Amount in cents
        currency='usd',
        payment_method_types=['card'],
    )
    return {'clientSecret': intent.client_secret}

def confirm_payment(request):
    client_secret = request.POST.get('clientSecret')
    try:
        intent = stripe.PaymentIntent.confirm(client_secret)
        if intent.status == 'succeeded':
            return redirect('payment_success')
        else:
            return JsonResponse({'status': 'failed'})
    except stripe.error.CardError as e:
        return JsonResponse({'error': str(e)})

def payment_success(request):
    return render(request, 'payment_success.html')


# This is a comment to make a small change in dev