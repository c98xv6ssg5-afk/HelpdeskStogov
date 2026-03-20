from Models.TicketModel import TicketModel


class TicketController:
    @classmethod
    def get(cls):
        return TicketModel.select()
    @classmethod
    def add(cls, name, description, category_id, user_id, status, priority_id, created_at, **kwargs):

        try:
            TicketModel.create(
                name=name,
                description=description,
                category_id=category_id,
                user_id=user_id,
                priority_id=priority_id,
                status=status,
                created_at=created_at,
            )
            return (True)
        except:
            return print(f'Ошибка')
    @classmethod
    def update(cls, id, **kwargs):
        try:
            for i, b in kwargs.items():  # i - название столбца или поля b - пустое значение, kwargs.items() - аргументы в виде списка-словарей
                TicketModel.update({i: b}).where(TicketModel.id == id).execute()
            return True
        except:
            return False
    @classmethod
    def delete(cls, id):
        try:
            TicketModel.delete_by_id(id)
            return True
        except:
            return False

