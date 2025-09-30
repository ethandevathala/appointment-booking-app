Appointment Booking App
Overview

This is a simple appointment booking web application built with Django and Stripe. It allows users to create appointments and process payments securely via Stripe.

Features

Create Appointments: Users can create appointments by providing provider names, appointment times, and client emails.

Stripe Integration: Secure payment handling using Stripe’s API.

Responsive UI: A user-friendly interface for booking appointments and processing payments.

Technologies Used

Django: The web framework used for building the backend.

Stripe API: For payment processing.

HTML/CSS: For the frontend.

JavaScript: Used for handling Stripe payments on the frontend.

Setup
Requirements

Python 3.x

Django

Stripe API keys (you need to sign up for Stripe and create your own keys)

Installation

Clone the repository:

git clone https://github.com/ethandevathala/appointment-booking-app.git
cd appointment-booking-app


Set up a virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`


Install dependencies:

pip install -r requirements.txt


Set up the .env file with your Stripe keys:

Create a .env file in the root of the project.

Add your STRIPE_SECRET_KEY and STRIPE_PUBLISHABLE_KEY.

Example .env file:

STRIPE_SECRET_KEY=your_stripe_secret_key
STRIPE_PUBLISHABLE_KEY=your_stripe_publishable_key


Run migrations:

python manage.py migrate


Start the development server:

python manage.py runserver


Visit http://127.0.0.1:8000/ to access the app.

Usage

Creating an Appointment: Go to the home page and fill out the form to create an appointment.

Processing Payment: After creating an appointment, you'll be redirected to the payment page where you can securely enter your payment details via Stripe.

Troubleshooting

Ensure your .env file contains the correct Stripe keys.

Make sure all migrations have been applied by running python manage.py migrate.
