from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import database
import models
import schemas
from ml_model import anomaly_detector
from gemini_service import generate_risk_summary

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="SmartSpend Fraud Detection API")

# Rule-based threshold
RULE_THRESHOLD_AMOUNT = 5000.0

@app.post("/transactions/", response_model=schemas.TransactionResponse)
def process_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(database.get_db)):
    # 1. Rule-Based Check (amount > $5,000)
    is_flagged_rule = transaction.amount > RULE_THRESHOLD_AMOUNT
    
    # 2. ML Anomaly Detection (Isolation Forest)
    is_anomaly_ml = anomaly_detector.predict(transaction.amount)
    
    # 3. Determine if suspicious
    is_suspicious = is_flagged_rule or is_anomaly_ml
    
    risk_summary = None
    if is_suspicious:
        # 4. Get Human-Readable Risk Summary from Gemini
        transaction_dict = transaction.model_dump()
        transaction_dict['is_flagged_rule'] = is_flagged_rule
        transaction_dict['is_anomaly_ml'] = is_anomaly_ml
        
        risk_summary = generate_risk_summary(transaction_dict)

    # 5. Store in PostgreSQL
    db_transaction = models.Transaction(
        amount=transaction.amount,
        location=transaction.location,
        timestamp=transaction.timestamp,
        category=transaction.category,
        is_flagged_rule=is_flagged_rule,
        is_anomaly_ml=is_anomaly_ml,
        risk_summary=risk_summary
    )
    
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    
    return db_transaction

@app.get("/transactions/{transaction_id}", response_model=schemas.TransactionResponse)
def get_transaction(transaction_id: int, db: Session = Depends(database.get_db)):
    db_transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
    if db_transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return db_transaction
