from Models.BaseModel import *
from Models.TicketModel import TicketModel
from Models.UserModel import UserModel


class ReportModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    name = TextField()
    ticket_id = ForeignKeyField(TicketModel, backref='id')
    user_id = ForeignKeyField(UserModel, backref='id')
    description = TextField()
