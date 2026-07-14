from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from models import Event, Project, Ministry, Contact, Testimony, Leader, Donation
from database import events_collection, projects_collection, ministries_collection, contacts_collection, testimonies_collection, leadership_collection, db
from payment_service import MpesaPayment
from bson import ObjectId
import os

app = FastAPI(title="Ahava Church API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def serialize_doc(doc):
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

# Events endpoints
@app.get("/events", response_model=List[dict])
async def get_events():
    events = list(events_collection.find())
    return [serialize_doc(event) for event in events]

@app.post("/events")
async def create_event(event: Event):
    result = events_collection.insert_one(event.dict())
    return {"id": str(result.inserted_id)}

@app.get("/events/{event_id}")
async def get_event(event_id: str):
    event = events_collection.find_one({"_id": ObjectId(event_id)})
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return serialize_doc(event)

# Projects endpoints
@app.get("/projects", response_model=List[dict])
async def get_projects():
    projects = list(projects_collection.find())
    return [serialize_doc(project) for project in projects]

@app.post("/projects")
async def create_project(project: Project):
    result = projects_collection.insert_one(project.dict())
    return {"id": str(result.inserted_id)}

@app.get("/projects/{status}")
async def get_projects_by_status(status: str):
    projects = list(projects_collection.find({"status": status}))
    return [serialize_doc(project) for project in projects]

# Ministries endpoints
@app.get("/ministries", response_model=List[dict])
async def get_ministries():
    ministries = list(ministries_collection.find())
    return [serialize_doc(ministry) for ministry in ministries]

@app.post("/ministries")
async def create_ministry(ministry: Ministry):
    result = ministries_collection.insert_one(ministry.dict())
    return {"id": str(result.inserted_id)}

# Contacts endpoints
@app.post("/contacts")
async def create_contact(contact: Contact):
    result = contacts_collection.insert_one(contact.dict())
    return {"id": str(result.inserted_id), "message": "Contact submitted successfully"}

@app.get("/contacts", response_model=List[dict])
async def get_contacts():
    contacts = list(contacts_collection.find())
    return [serialize_doc(contact) for contact in contacts]

# Testimonies endpoints
@app.post("/testimonies")
async def create_testimony(testimony: Testimony):
    result = testimonies_collection.insert_one(testimony.dict())
    return {"id": str(result.inserted_id), "message": "Testimony submitted for approval"}

@app.get("/testimonies")
async def get_approved_testimonies():
    testimonies = list(testimonies_collection.find({"approved": True}))
    return [serialize_doc(testimony) for testimony in testimonies]

# Leadership endpoints
@app.get("/leadership", response_model=List[dict])
async def get_leadership():
    leaders = list(leadership_collection.find())
    return [serialize_doc(leader) for leader in leaders]

@app.post("/leadership")
async def create_leader(leader: Leader):
    result = leadership_collection.insert_one(leader.dict())
    return {"id": str(result.inserted_id)}

# Donations collection
donations_collection = db.donations
mpesa = MpesaPayment()

# Payment endpoints
@app.post("/donations")
async def create_donation(donation: Donation):
    result = donations_collection.insert_one(donation.dict())
    return {"id": str(result.inserted_id), "message": "Donation recorded successfully"}

@app.post("/payments/mpesa")
async def initiate_mpesa_payment(payment_data: dict):
    phone = payment_data.get("phone")
    amount = payment_data.get("amount")
    donation_id = payment_data.get("donation_id")
    try:
        response = mpesa.stk_push(phone, amount, f"DONATION_{donation_id}")
        if response.get("ResponseCode") == "0":
            # Update donation with checkout request ID
            donations_collection.update_one(
                {"_id": ObjectId(donation_id)},
                {"$set": {"checkout_request_id": response.get("CheckoutRequestID")}}
            )
            return {"success": True, "message": "Payment initiated. Check your phone for M-Pesa prompt."}
        else:
            return {"success": False, "message": response.get("errorMessage", "Payment failed")}
    except Exception as e:
        return {"success": False, "message": str(e)}

@app.post("/payments/callback")
async def mpesa_callback(callback_data: dict):
    # Handle M-Pesa callback
    checkout_request_id = callback_data.get("Body", {}).get("stkCallback", {}).get("CheckoutRequestID")
    result_code = callback_data.get("Body", {}).get("stkCallback", {}).get("ResultCode")
    
    if result_code == 0:  # Success
        # Update donation status
        donations_collection.update_one(
            {"checkout_request_id": checkout_request_id},
            {"$set": {"status": "completed"}}
        )
    else:
        donations_collection.update_one(
            {"checkout_request_id": checkout_request_id},
            {"$set": {"status": "failed"}}
        )
    
    return {"ResultCode": 0, "ResultDesc": "Success"}

@app.get("/donations")
async def get_donations():
    donations = list(donations_collection.find())
    return [serialize_doc(donation) for donation in donations]

# Donations collection
donations_collection = db.donations
mpesa = MpesaPayment()

# Payment endpoints
@app.post("/donations")
async def create_donation(donation: Donation):
    result = donations_collection.insert_one(donation.dict())
    return {"id": str(result.inserted_id), "message": "Donation recorded successfully"}

@app.post("/payments/mpesa")
async def initiate_mpesa_payment(phone: str, amount: float, donation_id: str):
    try:
        response = mpesa.stk_push(phone, amount, f"DONATION_{donation_id}")
        if response.get("ResponseCode") == "0":
            donations_collection.update_one(
                {"_id": ObjectId(donation_id)},
                {"$set": {"checkout_request_id": response.get("CheckoutRequestID")}}
            )
            return {"success": True, "message": "Payment initiated. Check your phone for M-Pesa prompt."}
        else:
            return {"success": False, "message": response.get("errorMessage", "Payment failed")}
    except Exception as e:
        return {"success": False, "message": str(e)}

@app.post("/payments/callback")
async def mpesa_callback(callback_data: dict):
    checkout_request_id = callback_data.get("Body", {}).get("stkCallback", {}).get("CheckoutRequestID")
    result_code = callback_data.get("Body", {}).get("stkCallback", {}).get("ResultCode")
    
    if result_code == 0:
        donations_collection.update_one(
            {"checkout_request_id": checkout_request_id},
            {"$set": {"status": "completed"}}
        )
    else:
        donations_collection.update_one(
            {"checkout_request_id": checkout_request_id},
            {"$set": {"status": "failed"}}
        )
    
    return {"ResultCode": 0, "ResultDesc": "Success"}

@app.get("/donations/{donation_id}")
async def get_donation(donation_id: str):
    donation = donations_collection.find_one({"_id": ObjectId(donation_id)})
    if not donation:
        raise HTTPException(status_code=404, detail="Donation not found")
    return serialize_doc(donation)

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)