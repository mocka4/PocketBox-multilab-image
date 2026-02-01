import os

class Config:
    SECRET_KEY = "pocketbox-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///pocketbox.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False