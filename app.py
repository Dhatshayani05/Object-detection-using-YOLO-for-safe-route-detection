from flask import Flask
from flask import request
from draw_map import get_map
from flask import Flask, request, render_template

app = Flask(__name__)

#Home route with source & destination input
@app.route("/")
def home():
    return render_template('home.html')  # Show the HTML form

@app.route("/safe_route")
def safe_route():
    source = request.args.get('source')
    destination = request.args.get('destination')

    if not source or not destination:
        return "Error: Please provide source and destination!", 400  # HTTP 400 Bad Request
    
    get_map(source, destination)
    return render_template('routes.html')

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)