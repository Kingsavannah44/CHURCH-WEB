#!/usr/bin/env python3
"""
Setup script for Ahava Church Payment Integration
"""

import os
from dotenv import load_dotenv

def setup_mpesa_credentials():
    """Guide user through M-Pesa setup"""
    print("🏦 M-Pesa Payment Integration Setup")
    print("=" * 40)
    
    print("\n📋 To complete M-Pesa integration, you need:")
    print("1. M-Pesa Developer Account (https://developer.safaricom.co.ke)")
    print("2. Consumer Key and Consumer Secret")
    print("3. Business Shortcode")
    print("4. Passkey")
    
    print("\n🔧 Current Configuration:")
    load_dotenv()
    
    config_items = [
        ("MPESA_CONSUMER_KEY", "Consumer Key"),
        ("MPESA_CONSUMER_SECRET", "Consumer Secret"),
        ("MPESA_SHORTCODE", "Business Shortcode"),
        ("MPESA_PASSKEY", "Passkey"),
        ("MPESA_CALLBACK_URL", "Callback URL")
    ]
    
    for env_var, description in config_items:
        value = os.getenv(env_var, "Not set")
        status = "✅" if value != "Not set" and value != "your_consumer_key_here" and value != "your_consumer_secret_here" and value != "your_passkey_here" else "❌"
        print(f"{status} {description}: {value}")
    
    print("\n📝 Next Steps:")
    print("1. Update your .env file with actual M-Pesa credentials")
    print("2. For testing, use Safaricom sandbox environment")
    print("3. For production, change base_url in payment_service.py")
    print("4. Set up a public callback URL (use ngrok for testing)")
    
    print("\n🚀 To start the server:")
    print("cd backend")
    print("pip install -r requirements.txt")
    print("python main.py")

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n📦 Checking Dependencies...")
    
    required_packages = [
        'fastapi', 'uvicorn', 'pymongo', 'python-dotenv', 
        'pydantic', 'python-multipart', 'requests'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
    else:
        print("\n✅ All dependencies are installed!")

if __name__ == "__main__":
    print("🏛️  Ahava Church Payment Integration Setup")
    print("=" * 50)
    
    check_dependencies()
    setup_mpesa_credentials()
    
    print("\n💡 Tips:")
    print("- Test with small amounts first")
    print("- Monitor the callback endpoint for payment confirmations")
    print("- Keep your credentials secure and never commit them to version control")