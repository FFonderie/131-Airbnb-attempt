from flask import render_template
from .forms import LoginForm, BookingForm
from app import myapp_obj
from datetime import datetime

# home page
@myapp_obj.route('/')
def home():
    return render_template('home.html')

@myapp_obj.route('/members/<string:naame>/')
def member(naame):
    return naame

@myapp_obj.route('/booking/<string:bookingName>')
def booking(bookingName):
    form = BookingForm()
    return render_template('booking.html',
                           bookingName = bookingName,
                           form = form)

@myapp_obj.route('/listings')
def listings():
    listingsList = ["house1", "houseymcgee", "housey", "lord housington", "1 mouse -> 2 mice", "1 house -> 2 hice"]
    return render_template('listings.html',
                           listings = listingsList)

@myapp_obj.route('/details/<string:detailsName>')
def details(detailsName):
    theTime = datetime.now()
    return render_template('details.html',
                           detailsName = detailsName,
                           price = 100,
                           dateAvailable = theTime.strftime('%d/%m'))

@myapp_obj.route('/login')
def login():
    form = LoginForm()
    abc = {'name':'carlos'}
    return render_template('login.html',
                           users = abc,
                           form = form)

