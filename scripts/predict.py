import os
import joblib
import pandas as pd

# Load model package
def load_model():
    model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models', 'transaction_failure_model.pkl')
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found at {model_path}. Please run scripts/train_model.py first.")
    return joblib.load(model_path)

def predict_failure(model_package, inputs):
    pipeline = model_package['pipeline']
    merchant_failure_rates = model_package['merchant_failure_rates']
    default_failure_rate = model_package['default_failure_rate']
    
    # 1. Map Inputs to variables
    amount = float(inputs['amount'])
    bank = inputs['bank']
    payment_mode = inputs['payment_mode']
    network_strength = inputs['network_strength']
    merchant_category = inputs['merchant_category']
    hour = int(inputs['hour'])
    city_tier = inputs['city_tier']
    previous_failed_transactions = int(inputs['previous_failed_transactions'])
    merchant_id = int(inputs['merchant_id'])
    
    # 2. Feature Engineering
    is_peak_hour = 1 if 18 <= hour <= 22 else 0
    is_high_value_transaction = 1 if amount > 10000 else 0
    
    network_map = {'Good': 0.005, 'Average': 0.03, 'Poor': 0.45}
    network_risk_score = network_map.get(network_strength, 0.005)
    
    customer_failure_history = previous_failed_transactions
    merchant_failure_rate = merchant_failure_rates.get(merchant_id, default_failure_rate)
    is_repeated_failures = 1 if previous_failed_transactions > 3 else 0
    
    # 3. Create DataFrame matching training columns
    data = {
        'amount': [amount],
        'bank': [bank],
        'payment_mode': [payment_mode],
        'network_strength': [network_strength],
        'merchant_category': [merchant_category],
        'hour': [hour],
        'city_tier': [city_tier],
        'previous_failed_transactions': [previous_failed_transactions],
        'is_peak_hour': [is_peak_hour],
        'is_high_value_transaction': [is_high_value_transaction],
        'network_risk_score': [network_risk_score],
        'customer_failure_history': [customer_failure_history],
        'merchant_failure_rate': [merchant_failure_rate],
        'is_repeated_failures': [is_repeated_failures]
    }
    
    df = pd.DataFrame(data)
    
    # 4. Predict
    proba = pipeline.predict_proba(df)[0, 1]
    pred = pipeline.predict(df)[0]
    
    return pred, proba

def main():
    import sys
    import argparse
    
    print("="*60)
    print("Pine Labs Transaction Failure Prediction System")
    print("CLI Inference Tool")
    print("="*60)
    
    try:
        model_package = load_model()
    except Exception as e:
        print(f"Error loading model: {e}")
        return
        
    if len(sys.argv) > 1:
        # CLI Argument Mode
        parser = argparse.ArgumentParser(description="Predict transaction failure status.")
        parser.add_argument("--amount", type=float, required=True)
        parser.add_argument("--bank", type=str, required=True)
        parser.add_argument("--payment_mode", type=str, required=True)
        parser.add_argument("--network_strength", type=str, required=True)
        parser.add_argument("--merchant_category", type=str, required=True)
        parser.add_argument("--hour", type=int, required=True)
        parser.add_argument("--city_tier", type=str, required=True)
        parser.add_argument("--previous_failed_transactions", type=int, required=True)
        parser.add_argument("--merchant_id", type=int, required=True)
        
        try:
            args = parser.parse_args()
            inputs = vars(args)
        except Exception as e:
            print(f"Argument parsing error: {e}")
            return
    else:
        # Interactive Mode
        print("\nPlease enter transaction details below:")
        try:
            amount = float(input("Transaction Amount (INR, e.g., 2500): "))
            bank = input("Bank Name (SBI, HDFC, ICICI, Axis, Kotak, PNB, BOB, Yes Bank, Federal Bank, IndusInd): ").strip()
            payment_mode = input("Payment Mode (UPI, Card, Wallet, Net Banking): ").strip()
            network_strength = input("Device Network Strength (Good, Average, Poor): ").strip()
            merchant_category = input("Merchant Category (Grocery, Electronics, Restaurant, Pharmacy, Fashion): ").strip()
            hour = int(input("Hour of Day (0-23): "))
            city_tier = input("City Tier (Tier 1, Tier 2, Tier 3): ").strip()
            previous_failed_transactions = int(input("Previous consecutive failures for this customer (e.g., 0, 1, 2, 4): "))
            merchant_id = int(input("Merchant ID (1-100): "))
            
            inputs = {
                'amount': amount,
                'bank': bank,
                'payment_mode': payment_mode,
                'network_strength': network_strength,
                'merchant_category': merchant_category,
                'hour': hour,
                'city_tier': city_tier,
                'previous_failed_transactions': previous_failed_transactions,
                'merchant_id': merchant_id
            }
        except ValueError:
            print("\nError: Invalid input format. Please check numbers and categories.")
            return
        except KeyboardInterrupt:
            print("\nPrediction cancelled by user.")
            return
            
    try:
        pred, proba = predict_failure(model_package, inputs)
        
        print("\n" + "="*50)
        print("PREDICTION RESULT:")
        print(f"Failure Probability: {proba*100:.2f}%")
        if pred == 1:
            print("Status Flag: FAILURE RISK (HIGH)")
            print("Warning: The system recommends alerting the merchant/user to retry or check network/bank connection.")
        else:
            print("Status Flag: SUCCESS (LOW RISK)")
            print("Note: The transaction is highly likely to succeed.")
        print("="*50 + "\n")
    except Exception as e:
        print(f"Error performing prediction: {e}")

if __name__ == '__main__':
    main()
