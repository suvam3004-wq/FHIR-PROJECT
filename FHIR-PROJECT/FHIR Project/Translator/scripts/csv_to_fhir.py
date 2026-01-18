import csv
import uuid
import json
bundle_entries = []
with open("../data/rmhc_sample.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        patient_uuid = str(uuid.uuid4())
        observation_uuid = str(uuid.uuid4())
        patient = {
            "resourceType": "Patient",
            "id": patient_uuid,
            "identifier": [{
                "system": "http://example.org/rmhc/patient-id",
                "value": row["patient_id"]
            }],
            "gender": "male" if row["gender"] == "M" else "female",
            "birthDate": row["birth_date"],
            "active": True
        }
        observation = {
            "resourceType": "Observation",
            "id": observation_uuid,
            "status": "final",
            "code": {
                "text": "Body Weight"
            },
            "subject": {
                "reference": f"urn:uuid:{patient_uuid}"
            },
            "valueQuantity": {
                "value": float(row["weight"]),
                "unit": "kg"
            }
        }
        bundle_entries.append({
            "fullUrl": f"urn:uuid:{patient_uuid}",
            "resource": patient,
            "request": {
                "method": "POST",
                "url": "Patient"
            }
        })
        bundle_entries.append({
            "fullUrl": f"urn:uuid:{observation_uuid}",
            "resource": observation,
            "request": {
                "method": "POST",
                "url": "Observation"
            }
        })
bundle = {
    "resourceType": "Bundle",
    "type": "transaction",
    "entry": bundle_entries
}
with open("../Output/transaction_bundle.json", "w") as f:
    json.dump(bundle, f, indent=2)
print("Transaction bundle created for multiple patients")
