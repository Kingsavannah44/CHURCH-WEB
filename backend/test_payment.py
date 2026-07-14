#!/usr/bin/env python3
"""
Test script for payment integration
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_donation_creation():
    """Test creating a donation"""
    print("🧪 Testing donation creation...")
    
    donation_data = {
        "name": "Test Donor",
        "email": "test@example.com",
        "phone": "254712345678",
        "amount": 100.0,
        "category": "tithe",
        "payment_method": "mpesa",
        "message": "Test donation",
        "status": "pending"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/donations", json=donation_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Donation created with ID: {result['id']}")
            return result['id']
        else:
            print(f"❌ Failed to create donation: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def test_mpesa_payment(donation_id):
    """Test M-Pesa payment initiation"""
    if not donation_id:
        print("❌ Cannot test M-Pesa without donation ID")
        return
    
    print("🧪 Testing M-Pesa payment...")
    
    payment_data = {
        "phone": "254712345678",
        "amount": 100.0,
        "donation_id": donation_id
    }
    
    try:
        response = requests.post(f"{BASE_URL}/payments/mpesa", json=payment_data)
        result = response.json()
        
        if result.get("success"):
            print("✅ M-Pesa payment initiated successfully")
        else:
            print(f"❌ M-Pesa payment failed: {result.get('message')}")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_get_donations():
    """Test retrieving donations"""
    print("🧪 Testing donation retrieval...")
    
    try:
        response = requests.get(f"{BASE_URL}/donations")
        if response.status_code == 200:
            donations = response.json()
            print(f"✅ Retrieved {len(donations)} donations")
            for donation in donations[-3:]:  # Show last 3
                print(f"   - {donation['name']}: KES {donation['amount']} ({donation['status']})")
        else:
            print(f"❌ Failed to retrieve donations: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    print("🏛️  Ahava Church Payment Integration Test")
    print("=" * 45)
    
    # Test server connectivity
    try:
        response = requests.get(f"{BASE_URL}/donations")
        print("✅ Server is running")
    except Exception as e:
        print(f"❌ Server not accessible: {e}")
        print("Make sure the backend server is running (python main.py)")
        return
    
    # Run tests
    donation_id = test_donation_creation()
    test_get_donations()
    
    # Only test M-Pesa if credentials are configured
    print("\n⚠️  M-Pesa test requires valid credentials in .env file")
    test_choice = input("Test M-Pesa payment? (y/N): ").lower()
    if test_choice == 'y':
        test_mpesa_payment(donation_id)
    
    print("\n✅ Testing complete!")

if __name__ == "__main__":
    main()