# Flask Web Application

A simple Flask web application with configuration management and utility functions.

## Project Structure

```
my-project/
├── app.py          # Main Flask application
├── config.py       # Configuration classes
├── utils.py        # Utility functions and decorators
├── requirements.txt # Python dependencies
└── README.md       # This file
```

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python app.py
```

The server will start at `http://localhost:5000`

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/`      | GET    | Welcome message |
| `/health`| GET    | Health check |

## Configuration

Set environment variables for production:

```bash
export SECRET_KEY=your-secret-key
export FLASK_ENV=production
```

## License

MIT
