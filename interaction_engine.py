import pandas as pd
def load_data():
    return pd.read_csv("drug_data.csv")
def check_interactions(selected_drugs, patient_condition=None):
    data = load_data()
    warnings = []
    for drug in selected_drugs:
        drug_info = data[data["drug_name"] == drug]
        if drug_info.empty:
            continue
        if patient_condition:
            if drug_info.iloc[0]["disease_conflict"] == patient_condition:
                warnings.append(f"{drug} may conflict with {patient_condition}")

        interaction = drug_info.iloc[0]["interacts_with"]
        if interaction in selected_drugs:
            severity = drug_info.iloc[0]["severity"]
            warnings.append(f"{drug} interacts with {interaction} (Severity: {severity})")

    return warnings
