Instance: RMHCGenderConceptMap
InstanceOf: ConceptMap
Title: "RMHC Gender ConceptMap"
Description: "ConceptMap to translate legacy RMHC gender codes into standard FHIR administrative gender values."
Usage: #definition

* status = #active

* sourceUri = "http://example.org/rmhc/gender"
* targetUri = "http://hl7.org/fhir/administrative-gender"

* group[0].source = "http://example.org/rmhc/gender"
* group[0].target = "http://hl7.org/fhir/administrative-gender"

* group[0].element[0].code = #M
* group[0].element[0].display = "Male (Legacy)"
* group[0].element[0].target[0].code = #male
* group[0].element[0].target[0].display = "Male"
* group[0].element[0].target[0].equivalence = #equivalent

* group[0].element[1].code = #F
* group[0].element[1].display = "Female (Legacy)"
* group[0].element[1].target[0].code = #female
* group[0].element[1].target[0].display = "Female"
* group[0].element[1].target[0].equivalence = #equivalent
