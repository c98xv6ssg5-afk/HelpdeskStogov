from Models.KnowledgeBaseModel import KnowledgeBaseModel


class KnowledgeBaseController:
    @classmethod
    def get(cls):
        return KnowledgeBaseModel.select()
    @classmethod
    def add(cls, name, content, author_id, category_id, **kwargs):
        try:
            KnowledgeBaseModel.create(
                name=name,
                content=content,
                author_id=author_id,
                category_id=category_id,
            )
            return (True)
        except:
            return print(f'Ошибка')
    @classmethod
    def update(cls, id, **kwargs):
        try:
            for i, b in kwargs.items():  # i - название столбца или поля b - пустое значение, kwargs.items() - аргументы в виде списка-словарей
                KnowledgeBaseModel.update({i: b}).where(KnowledgeBaseModel.id == id).execute()
            return True
        except:
            return False
    @classmethod
    def delete(cls, id):
        try:
            KnowledgeBaseModel.delete_by_id(id)
            return True
        except:
            return False
