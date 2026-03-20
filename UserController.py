from Models.CommentModel import CommentModel


class CommentController:
    @classmethod
    def get(cls):
        return CommentModel.select()

    @classmethod
    def get_by_id(cls, id):
        try:
            return CommentModel.get_by_id(id)
        except:
            return None

    @classmethod
    def get_by_ticket(cls, ticket_id):
        try:
            return CommentModel.select().where(CommentModel.ticket_id == ticket_id)
        except:
            return None

    @classmethod
    def get_by_user(cls, user_id):
        try:
            return CommentModel.select().where(CommentModel.user_id == user_id)
        except:
            return None

    @classmethod
    def add(cls, ticket_id, user_id, description):

        try:
            CommentModel.create(
                ticket_id=ticket_id,
                user_id=user_id,
                description=description
            )
            return True
        except Exception as e:
            print(f"Ошибка при создании комментария: {e}")
            return False

    @classmethod
    def update(cls, id, **kwargs):

        CommentModel.update(kwargs).where(CommentModel.id == id).execute()

    @classmethod
    def delete(cls, id):
        try:
            CommentModel.delete_by_id(id)
            return True
        except Exception as e:
            print(f"Ошибка при удалении комментария: {e}")
            return False
