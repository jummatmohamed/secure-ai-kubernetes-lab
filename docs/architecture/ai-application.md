# AI Application Architecture

## Objective

Build a lightweight AI-style application consisting of two
independent Python FastAPI services.

## Components

### AI Gateway
- Port: 8000
- Endpoint: POST /ask
- Accepts user questions
- Forwards requests to Inference
- Returns HTTP 502 when Inference is unavailable

### AI Inference
- Port: 8001
- Endpoint: POST /predict
- Returns simulated network troubleshooting responses

## Communication

Client -> Gateway -> Inference -> Gateway -> Client

## Validation

| Test | Result |
|---|---|
| Gateway to Inference | PASS |
| Backend unavailable | HTTP 502 |
| Backend recovery | PASS |
| Request forwarding | PASS |

## Current Limitations

The inference service currently returns a simulated response.
No actual LLM or GPU is required for this version.

## Future Improvements

- Containerization
- Kubernetes deployment
- Cilium network segmentation
- Hubble traffic observation
- Actual LLM integration
