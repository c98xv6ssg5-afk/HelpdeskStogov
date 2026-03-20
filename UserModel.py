from Models.BaseModel import *


class PriorityModel(BaseModel):
    SUPER = 1
    MID = 2
    LOW = 3
    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)
