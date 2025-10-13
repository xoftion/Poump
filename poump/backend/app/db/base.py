# Import all the models, so that Base has them before being
# imported by Alembic
from app.db.base_class import Base
from app.models.post import Post, Analytics
from app.models.user import User
from app.models.account import Account
from app.models.asset import Asset
from app.models.log import Log