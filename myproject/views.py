from django.shortcuts import render, redirect
from django.http import JsonResponse
from myapp.models import Appointment
import stripe
from myapp.forms import AppointmentForm


stripe.api_key = 'sk_test_51SCpzh3uYsetuTg2ExG8cA4P4oAUGMbdaLlejOiYapbFl299QQskWsZMWOZecpjDw9R7A94KQPGHjq3NGnEN44n30050mxhWOky'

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
