from sqlmodel import SQLModel, Session, select, create_engine
from src.core.config import get_settings
from src.domain.user import User, UserRole
from src.core.security import hash_password

settings = get_settings()

engine = create_engine(settings.DATABASE_URL,
                       echo=False,
                       connect_args={"check_same_thread": False}
                       )


def get_session():
    with Session(engine) as session:
        yield session


def create_all_tables():
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        admin_exists = session.exec(select(User).where(
            User.role == UserRole.ADMIN)).first()

        if not admin_exists:
            admin = User(
                email="admin@projeto.com",
                hashed_password=hash_password("admin123"),
                full_name="Administrador",
                role=UserRole.ADMIN,
                is_active=True
            )
            session.add(admin)
            session.commit()
            print("Usuário admin inicial criado:")
            print("Email: admin@projeto.com")
            print("Senha: admin123")
        else:
            print("Usuário admin já existe.")
