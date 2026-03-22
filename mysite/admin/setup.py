from .views import UserAdmin
from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine


def setup_admin(hotel_app: FastAPI):
    admin = Admin(hotel_app, engine)
    admin.add_view(UserAdmin)