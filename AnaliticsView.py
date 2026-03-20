from Models.BaseModel import *


class RoleModel(BaseModel):
    # Фиксация идентификаторов ролей
    USER = 1  # Пользователь
    SPECIALIST = 2  # Специалист
    ADMIN = 3  # Администратор

    id = PrimaryKeyField(primary_key=True)
    name = TextField(unique=True)

    class Meta:
        table_name = "Role"
