import logging 
logging.basicConfig()
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

from sqlalchemy import create_engine, event
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./todo.db"
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": 
False},
    echo=True
)
@event.listens_for(engine, "before_cursor_execute")
def show_sql(conn, cursou, statement, parametrs, context, executemany):
    print("\n==========SQL==========")
    print(statement)
    print("Parameters:", parametrs)
    print("========================\n")

#print("DATABASE.PY LOADED")
#print("sqlalchemy echo =", engine.echo)

sessionLocal = sessionmaker(
    autocomit=False,
    autoflush=False,
    bind=engine
    )
Base = declarative_base()