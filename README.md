# VibeNames - Azure Cosmos DB Flask Web Application

<div align="center">

![VibeNames Logo](https://img.shields.io/badge/VibeNames-Azure%20Cosmos%20DB-blue?style=for-the-badge&logo=microsoft-azure)

A modern, responsive Flask web application for managing names with Azure Cosmos DB backend storage.

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green?style=flat-square&logo=flask)](https://flask.palletsprojects.com/)
[![Azure Cosmos DB](https://img.shields.io/badge/Azure-Cosmos%20DB-orange?style=flat-square&logo=microsoft-azure)](https://azure.microsoft.com/services/cosmos-db/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square&logo=bootstrap)](https://getbootstrap.com/)

</div>

## 🌟 Features

- **✅ Full CRUD Operations** - Create, Read, Update, Delete names with ease
- **✅ Real-time Search** - Filter names instantly as you type
- **✅ Responsive Design** - Works perfectly on desktop, tablet, and mobile
- **✅ Azure Cosmos DB Integration** - Scalable NoSQL database backend
- **✅ RESTful API** - JSON endpoints for programmatic access
- **✅ Modern UI** - Clean Bootstrap 5 interface with smooth animations
- **✅ Error Handling** - Comprehensive error management and user feedback
- **✅ Local Development** - Uses Azure Cosmos DB emulator for development

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** installed on your system
- **Docker** for running Azure Cosmos DB emulator
- **Git** for cloning the repository

### 1. Clone the Repository

```bash
git clone https://github.com/jaydestro/vibenames.git
cd vibenames
```

### 2. Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy environment template
copy .env.example .env  # Windows
# cp .env.example .env    # Linux/Mac

# Edit .env file with your settings
# IMPORTANT: Never hardcode credentials in source code!
```

**Required Environment Variables:**
- `COSMOS_KEY` - **REQUIRED**: Azure Cosmos DB access key (set in .env file)
- Other variables have sensible defaults for local development

**Security Note:** The application now requires the `COSMOS_KEY` to be set via environment variables and will not start without it. This follows security best practices by never hardcoding credentials in source code.

### 4. Start Azure Cosmos DB Emulator

```bash
docker run -p 8081:8081 -p 10250-10255:10250-10255 -it --rm mcr.microsoft.com/cosmosdb/linux/azure-cosmos-emulator:latest
```

Wait for the emulator to fully start (you'll see "Started" message).

### 5. Run the Application

```bash
python app.py
```

### 6. Access the Application

Open your browser and navigate to: **http://localhost:5000**

## 📁 Project Structure

```
vibenames/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables (local)
├── .env.example              # Environment template
├── .gitignore               # Git ignore rules
├── README.md               # This file
├── .copilot-instructions.md # GitHub Copilot instructions
│
├── config/
│   └── cosmos_config.py     # Azure Cosmos DB configuration with security best practices
│
├── models/
│   └── name_model.py       # Data model for name operations
│
├── routes/
│   └── name_routes.py      # Flask routes (web + API)
│
├── templates/              # Jinja2 HTML templates
│   ├── base.html          # Base template with navigation
│   ├── index.html         # Names list page
│   ├── add.html          # Add name form
│   ├── edit.html         # Edit name form
│   ├── 404.html          # 404 error page
│   └── 500.html          # 500 error page
│
└── static/                 # Static assets
    ├── css/
    │   └── style.css      # Custom CSS styles
    └── js/
        └── app.js         # Custom JavaScript
```

## 🛠️ Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| **Backend** | Python Flask | 2.3.3 |
| **Database** | Azure Cosmos DB | Latest |
| **Frontend** | Bootstrap | 5.3.0 |
| **Icons** | Bootstrap Icons | 1.10.0 |
| **Environment** | Python venv | Built-in |

## 🌐 API Endpoints

### Web Routes
- `GET /` - List all names with search functionality
- `GET /add` - Show add name form
- `POST /add` - Create new name
- `GET /edit/<id>` - Show edit form for specific name
- `POST /edit/<id>` - Update specific name
- `POST /delete/<id>` - Delete specific name

### REST API
- `GET /api/names` - Get all names (JSON)
- `GET /api/names?search=term` - Search names (JSON)
- `POST /api/names` - Create name (JSON)
- `PUT /api/names/<id>` - Update name (JSON)
- `DELETE /api/names/<id>` - Delete name (JSON)

### API Examples

#### Get All Names
```bash
curl http://localhost:5000/api/names
```

#### Create a Name
```bash
curl -X POST http://localhost:5000/api/names \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe"}'
```

#### Search Names
```bash
curl "http://localhost:5000/api/names?search=john"
```

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `COSMOS_ENDPOINT` | Azure Cosmos DB endpoint | `http://localhost:8081` | No |
| `COSMOS_KEY` | Azure Cosmos DB access key | None | **Yes** |
| `COSMOS_DATABASE_NAME` | Database name | `vibenames_db` | No |
| `COSMOS_CONTAINER_NAME` | Container name | `names` | No |
| `FLASK_SECRET_KEY` | Flask session secret | Development key | No |
| `FLASK_ENV` | Flask environment | `development` | No |
| `FLASK_DEBUG` | Debug mode | `true` | No |

**Security Features:**
- ✅ **No hardcoded credentials** - All sensitive data via environment variables
- ✅ **Automatic key validation** - Application won't start without required credentials
- ✅ **SSL warning suppression** - Proper handling for local emulator development
- ✅ **Connection validation** - Comprehensive error handling and user feedback

### Azure Cosmos DB Schema

```json
{
  "id": "unique-guid",
  "name": "John Doe",
  "created_at": "2025-09-02T11:39:52.123456",
  "updated_at": "2025-09-02T11:39:52.123456"
}
```

## 🎨 Screenshots

<details>
<summary>Click to view screenshots</summary>

### Names List View
- Clean, responsive table layout
- Real-time search functionality
- Edit and delete actions

### Add Name Form
- Simple, focused form design
- Real-time validation
- User-friendly error messages

### Mobile Responsive
- Optimized for all screen sizes
- Touch-friendly interface
- Consistent experience across devices

</details>

## 🚀 Deployment

### Local Development
The application is configured for local development with the Azure Cosmos DB emulator.

### Production Deployment
For production deployment:

1. **Update environment variables** to point to production Azure Cosmos DB
2. **Set secure secret keys** 
3. **Use production WSGI server** (gunicorn is included)
4. **Configure HTTPS** and proper SSL certificates
5. **Set up monitoring** and logging

Example production command:
```bash
gunicorn --bind 0.0.0.0:8000 app:app
```

## 🧪 Development

### Running Tests
```bash
# Install test dependencies
pip install pytest pytest-flask

# Run tests
pytest
```

### Development Workflow
1. Make changes to code
2. Flask auto-reloads in debug mode
3. Test changes in browser
4. Commit and push changes

### Adding New Features
The application is designed to be easily extensible:
- Add new routes in `routes/`
- Create new models in `models/`
- Add templates in `templates/`
- Include static assets in `static/`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 GitHub Copilot Instructions

This project includes comprehensive GitHub Copilot instructions in `.copilot-instructions.md`. Use these instructions to:
- Generate additional features
- Implement new CRUD operations
- Create responsive templates
- Add API endpoints
- Enhance error handling

## 🛡️ Security

- Input validation on all forms
- SQL injection protection (NoSQL)
- XSS protection via template escaping
- CSRF protection (Flask built-in)
- Secure session handling

For production:
- Use Azure Key Vault for secrets
- Implement proper authentication
- Add rate limiting
- Use HTTPS everywhere

## 📊 Performance

- Efficient Cosmos DB queries with proper indexing
- Connection pooling for database connections
- Optimized static asset delivery
- Responsive design for fast mobile experience

## 🐛 Troubleshooting

### Common Issues

**Application Won't Start - Missing COSMOS_KEY:**
- Error: "COSMOS_KEY not found. Set COSMOS_KEY in the environment or in the .env file"
- Solution: Add `COSMOS_KEY` to your `.env` file (see `.env.example`)
- Security: Never hardcode credentials in source code

**Cosmos DB Connection Errors:**
- Ensure emulator is running on port 8081
- Check firewall settings
- Verify endpoint URL in `.env`
- Confirm `COSMOS_KEY` is properly set

**Flask App Won't Start:**
- Activate virtual environment
- Install all requirements
- Check Python version (3.8+)

**Browser Caching Issues:**
- Hard refresh (Ctrl+F5 / Cmd+Shift+R)
- Clear browser cache
- Check for JavaScript console errors

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Azure Cosmos DB Team** for the excellent emulator
- **Flask Community** for the robust web framework
- **Bootstrap Team** for the beautiful UI components
- **GitHub Copilot** for development assistance

---

<div align="center">

**Built with ❤️ using Flask, Azure Cosmos DB, and Bootstrap**

[Report Bug](https://github.com/jaydestro/vibenames/issues) · [Request Feature](https://github.com/jaydestro/vibenames/issues) · [Documentation](https://github.com/jaydestro/vibenames/wiki)

</div>
