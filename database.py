from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:1234@127.0.0.1:3306/TodoApplicationDatabase'
SQLALCHEMY_DATABASE_URL = 'sqlite:///./todoAapp.db'
#SQLALCHEMY_DATABASE_URL = 'postgresql://postgres.hcarpvbosyjpkqhydesl:testzabir321ut@aws-0-eu-west-1.pooler.supabase.com:5432/postgres'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit = False, bind=engine)

Base = declarative_base()