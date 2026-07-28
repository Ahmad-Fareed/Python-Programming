from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://22D2Q2FXqsSdiwh.root:SZRhfLAKq63XB2AI@gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test?ssl_verify_cert=true&ssl_verify_identity=true"


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"ssl": 
                  {"ssl": True}}
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()