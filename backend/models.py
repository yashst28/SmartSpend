from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from database import Base
import datetime

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    location = Column(String, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, nullable=False)
    category = Column(String, nullable=False)
    
    # Analysis results
    is_flagged_rule = Column(Boolean, default=False)
    is_anomaly_ml = Column(Boolean, default=False)
    risk_summary = Column(String, nullable=True)
