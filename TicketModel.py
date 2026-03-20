from Models.BaseModel import *
from Models.CategoryModel import CategoryModel


class OfferModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    theme = TextField()
    category_id = ForeignKeyField(CategoryModel, backref='id')
    description = TextField()
    role = BooleanField()
