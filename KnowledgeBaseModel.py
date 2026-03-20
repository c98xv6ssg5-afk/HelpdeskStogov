from connect.connect import *

class BaseModel(Model):
    class Meta:
        database = connect()
