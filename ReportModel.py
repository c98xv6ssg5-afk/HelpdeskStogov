from Models.BaseModel import *
from Models.CategoryModel import CategoryModel
from Models.CommentModel import CommentModel
from Models.KnowledgeBaseModel import KnowledgeBaseModel
from Models.PriorityModel import PriorityModel
from Models.ReportModel import ReportModel
from Models.RoleModel import RoleModel
from Models.TicketModel import TicketModel
from Models.UserModel import UserModel
from Models.OfferModel import OfferModel


def create_tables():
    connect().create_tables(
        [
            UserModel,
            CategoryModel,
            OfferModel,
            RoleModel,
            ReportModel,
            CommentModel,
            TicketModel,
            PriorityModel,
            KnowledgeBaseModel
        ]
    )


def seed_roles():
    defult_roles = [
        (RoleModel.USER, "Пользователь"),
        (RoleModel.SPECIALIST, "Специалист"),
        (RoleModel.ADMIN, "Администратор"),
    ]
    for role_id, name in defult_roles:
        RoleModel.get_or_create(id=role_id, defaults={"name": name})


def seed_categories():
    defult_categories = [

        (CategoryModel.PHISICS_DAM, "Phisycs Damage", "Physical damage to PC"),
        (CategoryModel.INCIDENT, "Incident", "Incidentally error or problem"),
        (CategoryModel.MAINTENANCE, "Maintenance", "Maintenance"),
        (CategoryModel.SOFTWARE, "Software", "Software errors"),
        (CategoryModel.AUNTHEFICATION, "AUNTHEFICATION", "AUNTHEFICATION Errors"),
        (CategoryModel.OTHER, "Other", "Other"),

    ]

    for category_id, name, description in defult_categories:
        CategoryModel.get_or_create(
            id=category_id,
            defaults=
            {
                "name": name,
                "description": description,
            },
        )


if __name__ == "__main__":
    create_tables()
    seed_categories()
    seed_roles()
