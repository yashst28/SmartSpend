import os
import google.generativeai as genai

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def generate_risk_summary(transaction: dict) -> str:
    """
    Sends suspicious transaction details to Gemini API to get a human-readable risk summary.
    """
    if not GEMINI_API_KEY:
        return "Gemini API key not configured. Cannot generate text summary."
        
    try:
        model = genai.GenerativeModel('gemini-1.5-pro-latest')
        
        prompt = f"""
        Analyze the following transaction and provide a brief, human-readable Risk Summary (max 3 sentences)
        explaining why this transaction might be considered fraudulent or suspicious.
        
        Transaction Details:
        - Amount: ${transaction.get('amount')}
        - Location: {transaction.get('location')}
        - Timestamp: {transaction.get('timestamp')}
        - Category: {transaction.get('category')}
        - Rule-based Flag: {transaction.get('is_flagged_rule')}
        - ML Anomaly Flag: {transaction.get('is_anomaly_ml')}
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error generating risk summary: {str(e)}"
