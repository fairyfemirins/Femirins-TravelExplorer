from flask import render_template, request, redirect, url_for
from app import app
from app.models import Destination, init_db
from datetime import datetime

# Flag to ensure initialization runs once
_initialized = False

@app.before_request
def initialize():
    global _initialized
    if not _initialized:
        init_db()
        _initialized = True

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        departure = request.form.get('departure', '').strip()
        date = request.form.get('date', '')
        budget = float(request.form.get('budget', 0))
        
        # Redirect to results with filters
        return redirect(url_for('results', departure=departure, date=date, budget=budget))
    return render_template('index.html')

@app.route('/results')
def results():
    departure = request.args.get('departure', 'New York')
    date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    budget = float(request.args.get('budget', 1000))
    
    # Filter destinations by budget
    destinations = Destination.query.filter(Destination.min_price <= budget).all()
    
    # Sorting logic
    sort_by = request.args.get('sort', 'price')
    if sort_by == 'continent':
        destinations.sort(key=lambda x: x.continent)
    elif sort_by == 'country':
        destinations.sort(key=lambda x: x.country)
    elif sort_by == 'climate':
        destinations.sort(key=lambda x: x.climate)
    else:
        destinations.sort(key=lambda x: x.min_price)
    
    return render_template('results.html', destinations=destinations, departure=departure, date=date, budget=budget, sort_by=sort_by)