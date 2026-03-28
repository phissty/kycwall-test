from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    kyc_status = Column(String, default="NOT_VERIFIED")


class Wallet(Base):

    __tablename__ = "wallets"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    address = Column(String)
    balance = Column(Integer, default=0)