from app.crud.base import CRUDBase
from app.models.log import Log
from app.schemas.log import LogCreate, LogUpdate


class CRUDLog(CRUDBase[Log, LogCreate, LogUpdate]):
    pass


log = CRUDLog(Log)