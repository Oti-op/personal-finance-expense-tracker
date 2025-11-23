from sqlmodel import Field, SQLModel, create_engine

class expense(SQLModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    item: str
    price: float
    category: str

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)


def create_db_and_tables():  
    SQLModel.metadata.create_all(engine)  


if __name__ == "__main__":  
    create_db_and_tables()