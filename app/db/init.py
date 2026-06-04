from app.db.session import Base, engine
from app.models import analysis, job, resume, user  # noqa: F401


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
