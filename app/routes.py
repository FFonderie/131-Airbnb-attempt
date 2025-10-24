from flask import render_template
from .forms import LoginForm
from app import myapp_obj

@myapp_obj.route('/')
# view functions
def hello():
    return '<h1>hello world</h1>'

# http://127.0.0.1:5000/members/Carlos/
@myapp_obj.route('/members/<string:naame>/')
def member(naame):
    return naame

@myapp_obj.route('/home')
def home():
    return render_template('home.html')

@myapp_obj.route('/booking/<string:listingName>')
def booking(listingName):
    return render_template('booking.html', listingName=listingName)

@myapp_obj.route('/listings')
def listings():
    listingsList = ["house1", "houseymcgee", "housey", "lord housington", "1 mouse -> 2 mice", "1 house -> 2 hice"]
    return render_template('listings.html', listings=listingsList)

@myapp_obj.route('/login')
def login():
    form = LoginForm()
    abc = {'name':'carlos'}
    return render_template('login.html', users=abc, form=form)

