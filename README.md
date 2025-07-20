# My Flask App

This is a simple Flask application that demonstrates the use of Flask, requests, gunicorn, and streamlit.

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd my-flask-app
pip install -r requirements.txt
```

## Usage

To run the application, use the following command:

```bash
gunicorn app:app
```

This will start the server, and you can access the application at `http://127.0.0.1:8000`.

## Project Structure

```
my-flask-app
├── app
│   ├── __init__.py
│   ├── routes.py
│   └── templates
│       └── index.html
├── requirements.txt
└── README.md
```

## License

This project is licensed under the MIT License.