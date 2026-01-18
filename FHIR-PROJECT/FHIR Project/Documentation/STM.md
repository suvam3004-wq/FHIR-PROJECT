# Source to Target Mapping (STM)

This document defines the logical mapping between the legacy RMHC CSV data
and the corresponding FHIR R4 resources and elements.

The STM was prepared as a paper exercise prior to migration to ensure
semantic correctness and data integrity.


## Mapping Table

| Legacy CSV Column | Description | FHIR Resource | FHIR Element |
|------------------|------------|---------------|--------------|
| patient_id | Legacy patient identifier | Patient | Patient.identifier.value |
| first_name | Patient first name | Patient | Patient.name.given |
| last_name | Patient last name | Patient | Patient.name.family |
| gender | M/F values from legacy system | Patient | Patient.gender |
| dob | Date of birth | Patient | Patient.birthDate |
| obs_code | Observation type | Observation | Observation.code.text |
| obs_value | Observation value | Observation | Observation.valueQuantity |
| obs_date | Observation recorded date | Observation | Observation.effectiveDateTime |


## Notes

- Legacy identifiers are mapped to Patient.identifier to preserve original hospital MRNs.
- Gender values are normalized using a ConceptMap defined in the Rulebook.
- Observation data is stored separately to follow FHIR best practices.
- This STM guided the development of the Python-based Translator module.
