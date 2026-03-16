# Flask PostgreSQL Application

This project is a Flask web application that uses PostgreSQL as its database. It implements database migrations using Alembic and defines models with SQLAlchemy.

## Project Structure

```
flask-postgres-app
├── app
│   ├── __init__.py        # Initializes the Flask application and sets up the database connection
│   ├── models.py          # Defines SQLAlchemy models for the application
│   ├── routes.py          # Contains route definitions and request handling
│   └── config.py          # Configuration settings for the Flask application
├── migrations
│   └── env.py             # Alembic migration environment setup
├── requirements.txt        # Lists project dependencies
├── alembic.ini            # Alembic configuration settings
├── README.md              # Project documentation
└── run.py                 # Entry point for running the Flask application
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd flask-postgres-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Configure the database:**
   Update the `app/config.py` file with your PostgreSQL database URI.

5. **Run migrations:**
   ```
   alembic upgrade head
   ```

6. **Run the application:**
   ```
   python run.py
   ```

## Usage

- Access the application at `http://localhost:5000`.
- Use the defined routes to interact with the application.

## License

This project is licensed under the MIT License.