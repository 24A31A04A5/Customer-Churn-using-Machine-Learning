import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "customer_churn_model.pkl"
)

loaded_model = joblib.load(MODEL_PATH)

def predict_customer(
    age,
    gender,
    subscription,
    monthly_charges,
    tenure,
    tickets,
    satisfaction,
    usage,
    payment
):
    

    if age < 18 or age > 100:
        print("❌ Age must be between 18 and 100.")
        return
    if monthly_charges <= 0:
        print("❌ Monthly Charges must be greater than 0.")
        return

    if tenure < 0:
        print("❌ Tenure cannot be negative.")
        return

    if tickets < 0:
        print("❌ Support Tickets cannot be negative.")
        return

    if satisfaction < 1 or satisfaction > 10:
        print("❌ Satisfaction Score must be between 1 and 10.")
        return

    if usage < 0:
        print("❌ Usage Hours cannot be negative.")
        return

    if gender not in ["Male", "Female"]:
        print("❌ Gender must be Male or Female.")
        return

    if subscription not in ["Basic", "Premium", "Enterprise"]:
        print("❌ Invalid Subscription Type.")
        return

    if payment not in [
        "Credit Card",
        "Debit Card",
        "Net Banking",
        "UPI"
    ]:
        print("❌ Invalid Payment Method.")
        return


    if __name__ == "__main__":

        print("=" * 50)
        print("Customer Churn Prediction System")
        print("=" * 50)

        age = int(input("Age: "))
        gender = input("Gender (Male/Female): ")
        subscription = input("Subscription (Basic/Premium/Enterprise): ")
        monthly_charges = float(input("Monthly Charges: "))
        tenure = int(input("Tenure (Months): "))
        tickets = int(input("Support Tickets: "))
        satisfaction = int(input("Satisfaction Score (1-10): "))
        usage = float(input("Usage Hours Per Week: "))
        payment = input("Payment Method (Credit Card/Debit Card/Net Banking/UPI): ")

        predict_customer(
            age,
            gender,
            subscription,
            monthly_charges,
            tenure,
            tickets,
            satisfaction,
            usage,
            payment
        )