from Models.BaseModel import *
from Models.CategoryModel import CategoryModel
from Models.PriorityModel import PriorityModel
from Models.UserModel import UserModel


class TicketModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)
    description = TextField()
    category_id = ForeignKeyField(CategoryModel, backref='id')
    user_id = ForeignKeyField(UserModel, backref='id')
    priority_id = ForeignKeyField(PriorityModel, backref='id')
    status = TextField()
    created_at = DateField()