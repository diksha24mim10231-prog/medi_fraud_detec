def detect_fraud(bill, cghs, state_avg):
    
    if bill > cghs * 1.2:
        return "Fraud Detected 🚨"
    
    elif bill > state_avg * 1.3:
        return "Suspicious ⚠"
    
    else:
        return "Normal ✅"
    