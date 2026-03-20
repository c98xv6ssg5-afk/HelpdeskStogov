from Models.BaseModel import *


class CategoryModel(BaseModel):
    PHISICS_DAM = 1
    INCIDENT = 2
    MAINTENANCE = 3
    SOFTWARE = 4
    AUNTHEFICATION = 5
    OTHER = 6

    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)
    description = TextField()
