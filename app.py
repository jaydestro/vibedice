import os
from datetime import datetime
from flask import Flask, render_template
from dotenv import load_dotenv
from config.cosmos_config import cosmos_config
from routes.name_routes import name_routes

# Load environment variables
load_dotenv()


def create_app():
    """Create and configure the Flask application"""
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    # Custom template filters
    @app.template_filter('format_datetime')
    def format_datetime(date_string):
        """Format datetime string for display"""
        if not date_string:
            return 'N/A'
        try:
            # Parse ISO format datetime
            dt = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
            return dt.strftime('%b %d, %Y %H:%M')
        except (ValueError, AttributeError):
            # Fallback to simple string formatting
            return date_string[:19].replace('T', ' ') if date_string else 'N/A'
    
    # Initialize Cosmos DB
    if not cosmos_config.initialize():
        print("Warning: Failed to initialize Cosmos DB connection")
    
    # Register blueprints
    app.register_blueprint(name_routes)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('404.html'), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return render_template('500.html'), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    port = int(os.getenv('PORT', 5000))
    host = os.getenv('HOST', '127.0.0.1')
    
    print(f"Starting VibeDice Flask App...")
    print(f"Visit: http://{host}:{port}")
    
    app.run(host=host, port=port, debug=app.config['DEBUG'])
