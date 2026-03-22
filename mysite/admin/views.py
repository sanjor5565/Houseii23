from mysite.database.models import User,City,Property,District
from sqladmin import ModelView


class UserAdmin(ModelView, model=User):
    column_list = [User.first_name, User.last_name]
