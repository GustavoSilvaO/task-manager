import os
class Config:
    DEBUG = os.getenv('FLASK_DEBUG', '0') == '1'
    TESTING = False
