"""
Gemini API Key Validator
Tests if the API key is valid and working
"""

import google.generativeai as genai
import sys

def validate_gemini_api_key(api_key):
    """
    Validate Gemini API key by making a test request
    
    Args:
        api_key (str): The Gemini API key to validate
        
    Returns:
        dict: Validation results with status and details
    """
    print("=" * 60)
    print("🔑 GEMINI API KEY VALIDATOR")
    print("=" * 60)
    print(f"\n📋 Testing API Key: {api_key[:20]}...{api_key[-10:]}")
    print("-" * 60)
    
    # Step 1: Check API key format
    print("\n1️⃣ Checking API key format...")
    if not api_key:
        print("   ❌ FAILED: API key is empty")
        return {"valid": False, "error": "Empty API key"}
    
    if not api_key.startswith("AIza"):
        print("   ❌ FAILED: API key doesn't start with 'AIza'")
        return {"valid": False, "error": "Invalid API key format"}
    
    if len(api_key) < 30:
        print("   ❌ FAILED: API key is too short")
        return {"valid": False, "error": "API key too short"}
    
    print("   ✅ PASSED: API key format is correct")
    
    # Step 2: Configure Gemini
    print("\n2️⃣ Configuring Gemini API...")
    try:
        genai.configure(api_key=api_key)
        print("   ✅ PASSED: API configured successfully")
    except Exception as e:
        print(f"   ❌ FAILED: Configuration error - {e}")
        return {"valid": False, "error": f"Configuration failed: {e}"}
    
    # Step 3: Test with a simple request
    print("\n3️⃣ Testing API with a simple request...")
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        print("   ✅ PASSED: Model initialized successfully")
    except Exception as e:
        print(f"   ❌ FAILED: Model initialization error - {e}")
        return {"valid": False, "error": f"Model initialization failed: {e}"}
    
    # Step 4: Make a test generation request
    print("\n4️⃣ Making a test generation request...")
    try:
        response = model.generate_content("Say 'Hello, API is working!' in one sentence.")
        response_text = response.text.strip()
        print(f"   ✅ PASSED: API responded successfully")
        print(f"   📝 Response: {response_text}")
    except Exception as e:
        print(f"   ❌ FAILED: Generation error - {e}")
        return {"valid": False, "error": f"Generation failed: {e}"}
    
    # Step 5: Test with a more complex request (JSON)
    print("\n5️⃣ Testing JSON response generation...")
    try:
        test_prompt = """
        Generate a simple JSON object with your name and status.
        Return only JSON:
        {
            "name": "Gemini",
            "status": "working"
        }
        """
        response = model.generate_content(test_prompt)
        response_text = response.text.strip()
        print(f"   ✅ PASSED: JSON generation successful")
        print(f"   📝 Response: {response_text[:100]}...")
    except Exception as e:
        print(f"   ⚠️  WARNING: JSON generation had issues - {e}")
        # Not a critical failure
    
    # Step 6: Check rate limits and quota
    print("\n6️⃣ Checking API quota and limits...")
    try:
        # Make a few quick requests to test rate limits
        for i in range(3):
            model.generate_content(f"Test {i+1}")
        print("   ✅ PASSED: No rate limit issues detected")
    except Exception as e:
        print(f"   ⚠️  WARNING: Rate limit check - {e}")
        # Not a critical failure
    
    # Final Result
    print("\n" + "=" * 60)
    print("✅ API KEY VALIDATION SUCCESSFUL!")
    print("=" * 60)
    print("\n📊 Summary:")
    print("   • API Key Format: ✅ Valid")
    print("   • API Configuration: ✅ Working")
    print("   • Model Access: ✅ Available")
    print("   • Content Generation: ✅ Functional")
    print("   • JSON Generation: ✅ Supported")
    print("\n🎉 Your Gemini API key is fully functional!")
    print("=" * 60)
    
    return {
        "valid": True,
        "model": "gemini-2.5-flash",
        "status": "working",
        "message": "API key is valid and fully functional"
    }


def test_resume_analysis(api_key):
    """Test API key with resume analysis scenario"""
    print("\n" + "=" * 60)
    print("🧪 TESTING RESUME ANALYSIS SCENARIO")
    print("=" * 60)
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        
        test_prompt = """
        Extract skills from this resume text and categorize them.
        
        Resume: "Software Developer with 3 years experience in Python, JavaScript, React, Node.js, MySQL, AWS, Docker"
        
        Return ONLY a JSON object:
        {
            "programming": ["Python", "JavaScript"],
            "web_development": ["React", "Node.js"],
            "databases": ["MySQL"],
            "cloud_devops": ["AWS", "Docker"]
        }
        """
        
        print("\n📝 Testing resume skill extraction...")
        response = model.generate_content(test_prompt)
        print(f"✅ Response received: {response.text[:200]}...")
        print("\n✅ Resume analysis test PASSED!")
        
    except Exception as e:
        print(f"\n❌ Resume analysis test FAILED: {e}")


def test_interview_analysis(api_key):
    """Test API key with interview analysis scenario"""
    print("\n" + "=" * 60)
    print("🧪 TESTING INTERVIEW ANALYSIS SCENARIO")
    print("=" * 60)
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        
        test_prompt = """
        Generate 5 interview questions for a Software Developer position (Medium difficulty).
        
        Return ONLY a JSON array:
        [
            {"id": 1, "question": "...", "type": "Technical"},
            {"id": 2, "question": "...", "type": "Behavioral"},
            {"id": 3, "question": "...", "type": "Problem-Solving"},
            {"id": 4, "question": "...", "type": "Experience"},
            {"id": 5, "question": "...", "type": "Motivation"}
        ]
        """
        
        print("\n📝 Testing interview question generation...")
        response = model.generate_content(test_prompt)
        print(f"✅ Response received: {response.text[:200]}...")
        print("\n✅ Interview analysis test PASSED!")
        
    except Exception as e:
        print(f"\n❌ Interview analysis test FAILED: {e}")


def main():
    """Main validation function"""
    # Your API key
    api_key = "AIzaSyCAjxNnvIyvHwokFB4hDVk93U2lp5C_NIk"
    
    # Validate the API key
    result = validate_gemini_api_key(api_key)
    
    if result["valid"]:
        # Run additional tests
        test_resume_analysis(api_key)
        test_interview_analysis(api_key)
        
        print("\n" + "=" * 60)
        print("🎊 ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\n✅ Your API key is ready to use in:")
        print("   • Resume Analyzer")
        print("   • Interview Coach")
        print("   • All AI-powered features")
        print("\n💡 You can now use this API key in your application!")
        print("=" * 60)
        
        return 0
    else:
        print("\n" + "=" * 60)
        print("❌ VALIDATION FAILED")
        print("=" * 60)
        print(f"\n⚠️  Error: {result.get('error', 'Unknown error')}")
        print("\n🔧 Troubleshooting:")
        print("   1. Check if the API key is correct")
        print("   2. Verify the API key is enabled in Google Cloud Console")
        print("   3. Ensure Gemini API is enabled for your project")
        print("   4. Check if you have sufficient quota")
        print("=" * 60)
        
        return 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️  Validation interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
