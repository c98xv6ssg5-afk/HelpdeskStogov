from Models.UserModel import UserModel
from Models.RoleModel import RoleModel
import bcrypt


class UserController:
    @classmethod
    def create_user(cls, name, password, role_id):
        try:
            hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
            user = UserModel.create(
                name=name,
                password=hashed,
                role_id=role_id
            )
            return user
        except Exception as e:
            print("Ошибка создания пользователя:", e)
            return None
    @classmethod
    def get_all(cls):
        return UserModel.select()
    @classmethod
    def get_by_id(cls, user_id):
        return UserModel.get_or_none(UserModel.id == user_id)
    @classmethod
    def update_user(cls, user_id, **kwargs):
        try:
            if 'password' in kwargs:
                kwargs['password'] = bcrypt.hashpw(kwargs['password'].encode(), bcrypt.gensalt()).decode()
            UserModel.update(kwargs).where(UserModel.id == user_id).execute()
            return True
        except Exception as e:
            print("Ошибка обновления:", e)
            return False
    @classmethod
    def delete_user(cls, user_id):
        try:
            UserModel.delete_by_id(user_id)
            return True
        except Exception as e:
            print("Ошибка удаления:", e)
            return False
    @classmethod
    def authenticate(cls, name, password):
        user = UserModel.get_or_none(UserModel.name == name)
        if not user:
            return None

        if bcrypt.checkpw(password.encode(), user.password.encode()):
            return user
        return None
