import pandas as pd

def load_data():
    data = pd.read_excel("average_fraud_dataset.xlsx")
    
    # clean column names (important)
    data.columns = data.columns.str.strip()
    
    return data


def get_values(data, user_surgery, user_bill):
    
    # clean input
    user_surgery = user_surgery.strip().lower()
    data['Surgery'] = data['Surgery'].str.strip().str.lower()
    
    # filter by surgery
    filtered_data = data[data['Surgery'] == user_surgery]
    
    if filtered_data.empty:
        return None, None
    
    # find closest billed amount
    filtered_data = filtered_data.copy()
    filtered_data['diff'] = abs(filtered_data['Billed_Amount'] - user_bill)
    
    closest_row = filtered_data.loc[filtered_data['diff'].idxmin()]
    
    cghs = float(closest_row['CGHS_Rate'])
    state_avg = float(closest_row['State_Average'])
    
    return cghs, state_avg