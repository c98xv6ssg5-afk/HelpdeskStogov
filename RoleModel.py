from Models.BaseModel import *
from Models.CategoryModel import CategoryModel
from Models.UserModel import UserModel


class KnowledgeBaseModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)
    author_id = ForeignKeyField(UserModel, backref='id')
    staties = TextField()
    category_id = ForeignKeyField(CategoryModel, backref='id')