from Models.BaseModel import *
from Models.TicketModel import TicketModel
from Models.UserModel import UserModel


class CommentModel(BaseModel):
    id = PrimaryKeyField(primary_key=True)
    user_id = ForeignKeyField(UserModel, backref='id')
    ticket_id = ForeignKeyField(TicketModel, backref='id')
    description = TextField()