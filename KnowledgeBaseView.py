from Models.BaseModel import *
from Models.RoleModel import RoleModel
from Models.OfferModel import OfferModel


class UserModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)
    password = TextField(unique=True)
    role_id = ForeignKeyField(RoleModel, backref='id')
    offer_id = ForeignKeyField(OfferModel, backref='id')
