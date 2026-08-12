# Technical Setup Guide And Documentation: HabotConnect Backend System

Welcome To The Technical Documentation For The **HabotConnect Backend Prototype Engine**. This Project Represents A Production-Ready RESTful Backend Service Designed For Connecting Parents With Learning Support Assistants (LSAs) For Children Facing Learning Difficulties.

---

## Technical Architecture Overview

### Architectural Model Comparison: Model-View-Template (MVT) Vs. Model-View-Controller (MVC)

The HabotConnect Backend Platform Is Built Using **Django** And **Django REST Framework (DRF)**. Below Is A Comparative Analysis Of Structural Architecture Principles:

* **Model-View-Template (MVT Structure - Django Framework Default):**
  * **Model (`Models.py`):** Defines The Data Structures, Database Schema Models, Relationships, And Business Constraints (E.G., Parent, LSA Profile, Booking Request, Payment).
  * **View (`Views.py`):** Encapsulates Business Logic Processing, Payload Validation Handling, Gateway Dispatches, Database Query Handling, And HTTP Controller Actions.
  * **Template:** Handles HTML/UI Presentation Rendering. In DRF RESTful Systems, JSON Serializers (`Serializers.py`) Replace Traditional HTML Templates To Render Structured Data Payloads.

* **Model-View-Controller (MVC Structure - Traditional Framework Standard):**
  * **Model:** Handles Data Entities And Database Persistence.
  * **View:** Displays UI Data Layout To Users.
  * **Controller:** Receives User Route Requests, Orchestrates Business Operations, And Updates The View.

**Architectural Choice Rationale:**
For HabotConnect, Combining **Django MVT** With **Django REST Framework** Provides High Speed Development, Built-In Security Protections, Automated Relational Migrations, Relational ORM Eager Loading Capabilities, And Decoupled Serialization Payloads.

---

## Database Relational Schema Topology

The System Relational Database Consists Of 5 Primary Entity Models:

1. **`Skill`**: Stores Specialization Categories (E.G., Autism Support, Dyslexia Assistance, ADHD Coaching).
2. **`Parent`**: Stores Parent Account Contact Profiles.
3. **`LsaProfile`**: Stores Assistant Profiles Including Hourly Service Rates, Bio Information, And Associated Specializations (ManyToMany Relationship With `Skill`).
4. **`BookingRequest`**: Manages Session Reservations Linking Parents With Assistants. Contains Datetime Fields (`start_time`, `end_time`), Lifecycle Status Flags (`PENDING`, `CONFIRMED`, `FAILED`, `CANCELLED`), And Composite Indexes.
5. **`Payment`**: Logs Financial Transactions Linked To Bookings With Gateway Event Tracking (`PENDING`, `SUCCESS`, `FAILURE`).

---

## Solving The N+1 Database Query Problem

### Problem Statement
In Standard ORM Implementations, Fetching $N$ Learning Support Assistants And Iterating Over Their Skill Sets Or Booking Histories Triggers $1$ Initial Query To Fetch Assistants, Plus $N$ Additional Queries To Fetch Associated Skills for Each Assistant (Total $N+1$ Queries). Under Heavy Request Volumes, This Pattern Significantly Degrades Performance.

### Technical Solution Implemented
In `LsaApp/Views.py`, The `LsaSearchAPIView` Solves The N+1 Database Query Problem Using ORM Eager Loading:

```python
# Eager Relational Prefetching Fixing The N+1 Problem
queryset = LsaProfile.objects.filter(is_available=True).prefetch_related(
    'skills',
    Prefetch(
        'booking_requests',
        queryset=BookingRequest.objects.filter(
            status__in=[BookingRequest.STATUS_PENDING, BookingRequest.STATUS_CONFIRMED]
        )
    )
)
```

### Measured Performance Impact
* **Without Optimization:** $1 + N$ SQL Queries Executed.
* **With Prefetch Optimization:** Exactly **3 SQL Queries** Executed Regardless Of Whether $N = 10$ Or $N = 10,000$ Assistants Are Returned.

---

## RESTful API Endpoint Specifications

### 1. Create Booking Request
* **Endpoint:** `POST /api/v1/bookings/`
* **Description:** Reserves A Learning Support Session. Validates Time Sequence And Enforces Overlapping Session Prevention.
* **Sample Request Payload:**
```json
{
  "parent": 1,
  "lsa": 1,
  "start_time": "2026-08-15T10:00:00Z",
  "end_time": "2026-08-15T12:00:00Z"
}
```
* **Sample Success Response (`201 CREATED`):**
```json
{
  "Message": "Booking Request Successfully Created And Pending Payment Confirmation",
  "Booking": {
    "id": 2,
    "parent": 1,
    "lsa": 1,
    "start_time": "2026-08-15T10:00:00Z",
    "end_time": "2026-08-15T12:00:00Z",
    "status": "PENDING"
  },
  "GatewayDispatch": {
    "Success": true,
    "Status": "SUCCESS",
    "TransactionId": "TXN-HABOT-2-MOCK"
  }
}
```
* **Sample Validation Error Response (`400 BAD REQUEST`):**
```json
{
  "Message": "Booking Request Input Validation Failed",
  "Errors": {
    "Error": [
      "Double Booking Rejection. Overlapping Reserved Session Exists For Selected Learning Support Assistant."
    ]
  }
}
```

---

### 2. Search Available Learning Support Assistants
* **Endpoint:** `GET /api/v1/lsas/search/`
* **Query Parameters:** `skill` (Optional - E.G., `Autism`)
* **Sample Request:** `GET /api/v1/lsas/search/?skill=Autism`
* **Sample Response (`200 OK`):**
```json
{
  "Message": "Learning Support Assistants Retrieved Successfully",
  "Count": 1,
  "Assistants": [
    {
      "id": 1,
      "name": "Alexander Wright",
      "bio": "Certified Special Needs Specialist With 7+ Years Experience In Autism Spectrum Care",
      "hourly_rate": "45.00",
      "is_available": true,
      "skills": [
        {
          "id": 1,
          "name": "Autism Support",
          "description": "Specialized Behavioural And Sensory Support For Autistic Children"
        }
      ]
    }
  ]
}
```

---

### 3. Payment Gateway Webhook Notification
* **Endpoint:** `POST /api/v1/payments/webhook/`
* **Description:** Receives Asynchronous Status Updates From Gateway Provider And Dynamically Transitions Booking Lifecycle State.
* **Sample Success Webhook Payload:**
```json
{
  "booking_id": 2,
  "status": "SUCCESS",
  "transaction_id": "TXN-GATEWAY-88492"
}
```
* **Sample Success Response (`200 OK`):**
```json
{
  "Message": "Payment Event Processed. Booking Status Successfully Transitioned To Confirmed",
  "BookingId": 2,
  "BookingStatus": "CONFIRMED",
  "PaymentStatus": "SUCCESS"
}
```

---

## Local Setup And Execution Guide

### Prerequisites
* Python 3.10 Or Higher
* Pip Package Manager

### Installation Steps

1. **Install Dependencies:**
   ```powershell
   pip install -r Requirements.txt
   ```

2. **Execute Database Migrations:**
   ```powershell
   python Manage.py migrate
   ```

3. **Populate Initial Sample Fixtures Data:**
   ```powershell
   python SeedData.py
   ```

4. **Run Local Development Server:**
   ```powershell
   python Manage.py runserver 8000
   ```
   Access Base API Endpoints At: `http://127.0.0.1:8000/api/v1/`

---

## Automated Unit Testing And Continuous Integration

### Executing Automated Test Suite
To Execute Pytest Unit Tests Local Suite:
```powershell
python -m pytest
```

Alternatively, Execute Via Django Native Test Harness:
```powershell
python Manage.py test LsaApp
```

### GitHub Actions CI Workflow
The CI Pipeline Configured In `.github/workflows/Ci.yml` Automatically Triggers On Code Push Events To Verify:
1. Workspace Code Checkout
2. Python Runtime Environment Initialization
3. Dependency Installation
4. Database Schema Migration Execution
5. Automated Pytest Test Execution
