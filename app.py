from flask import Flask, send_from_directory
from config import Config
from database import db
from routes.auth import auth_bp
from routes.customers import customer_bp
from flask_cors import CORS

app = Flask(__name__, static_folder='static')
app.config.from_object(Config)
db.init_app(app)
CORS(app)

# Register routes
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(customer_bp, url_prefix='/api')

@app.route('/')
def home():
    # Instead of JSON, serve the HTML page
    return send_from_directory(app.static_folder, 'index.html')

# Optional alternate route
@app.route('/web')
def web():
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
