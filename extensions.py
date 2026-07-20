# extensions.py

from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Create the db object here
db = SQLAlchemy()

# Create the migrate object
migrate = Migrate()