## Infrastructure Setup

The HAPI FHIR JPA server was deployed using Docker to ensure a consistent and reproducible runtime environment.

The server was instantiated using the following Docker command:

docker run -d --name hapi_fhir_server -p 8080:8080 hapiproject/hapi:latest

### Port Mapping Explanation
The HAPI FHIR server runs internally on port 8080 inside the container.
The Docker port mapping (8080:8080) bridges the container port to the host machine,
allowing local access to the FHIR REST API at:

http://localhost:8080/fhir

Docker was chosen to avoid dependency conflicts and to ensure uniform execution
across different systems.
