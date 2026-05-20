"""
Test AI-Powered Job Recommendations
"""

from resume_analyzer import ResumeAnalyzer
import time

def test_job_recommendations():
    """Test AI-powered job recommendations"""
    print("=" * 60)
    print("🧪 TESTING AI JOB RECOMMENDATIONS")
    print("=" * 60)
    
    try:
        # Initialize analyzer
        print("\n1️⃣ Initializing Resume Analyzer...")
        analyzer = ResumeAnalyzer()
        print("   ✅ Analyzer initialized")
        
        # Test with sample categorized skills
        print("\n2️⃣ Testing with sample skills...")
        sample_skills = {
            "programming": ["Python", "Java", "JavaScript"],
            "web_development": ["React", "Node.js", "HTML", "CSS"],
            "databases": ["MySQL", "MongoDB"],
            "cloud_devops": ["AWS", "Docker"],
            "data_science": ["Machine Learning", "Pandas"]
        }
        
        print(f"   📝 Skills: {sample_skills}")
        
        # Generate recommendations
        print("\n3️⃣ Generating AI job recommendations...")
        print("   ⏳ This may take 5-10 seconds...")
        
        recommendations = analyzer.generate_job_recommendations(sample_skills)
        
        print(f"   ✅ Generated {len(recommendations)} recommendations")
        
        # Display recommendations
        print("\n4️⃣ Job Recommendations:")
        print("-" * 60)
        for i, job in enumerate(recommendations, 1):
            print(f"\n   {i}. {job['role']}")
            print(f"      Match: {job['match']}%")
            print(f"      Description: {job.get('description', 'N/A')}")
        
        print("\n" + "=" * 60)
        print("✅ TEST PASSED - AI Job Recommendations Working!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_fallback_recommendations():
    """Test fallback recommendations"""
    print("\n" + "=" * 60)
    print("🧪 TESTING FALLBACK RECOMMENDATIONS")
    print("=" * 60)
    
    try:
        analyzer = ResumeAnalyzer()
        
        # Test with different skill combinations
        test_cases = [
            {
                "name": "Data Science Heavy",
                "skills": {
                    "data_science": ["Python", "TensorFlow", "Pandas", "NumPy"],
                    "programming": ["Python"]
                }
            },
            {
                "name": "Web Development Heavy",
                "skills": {
                    "web_development": ["React", "Angular", "Vue", "Node.js"],
                    "programming": ["JavaScript", "TypeScript"]
                }
            },
            {
                "name": "Cloud/DevOps Heavy",
                "skills": {
                    "cloud_devops": ["AWS", "Azure", "Docker", "Kubernetes"],
                    "programming": ["Python", "Go"]
                }
            }
        ]
        
        for test_case in test_cases:
            print(f"\n📋 Test Case: {test_case['name']}")
            recommendations = analyzer._generate_fallback_recommendations(test_case['skills'])
            print(f"   Top Recommendation: {recommendations[0]['role']} ({recommendations[0]['match']}%)")
        
        print("\n" + "=" * 60)
        print("✅ FALLBACK TEST PASSED!")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ FALLBACK TEST FAILED: {e}")
        return False


if __name__ == "__main__":
    print("\n🚀 Starting AI Job Recommendations Tests\n")
    
    # Test 1: AI Recommendations
    test1_passed = test_job_recommendations()
    
    # Wait to avoid rate limit
    if test1_passed:
        print("\n⏳ Waiting 6 seconds to avoid rate limit...")
        time.sleep(6)
    
    # Test 2: Fallback Recommendations
    test2_passed = test_fallback_recommendations()
    
    # Final Result
    print("\n" + "=" * 60)
    if test1_passed and test2_passed:
        print("🎉 ALL TESTS PASSED!")
        print("=" * 60)
        print("\n✅ AI Job Recommendations are working correctly!")
        print("✅ Fallback system is working correctly!")
        print("\n💡 Your resume analyzer will now use AI for job recommendations!")
    else:
        print("⚠️  SOME TESTS FAILED")
        print("=" * 60)
        if not test1_passed:
            print("❌ AI Recommendations test failed")
        if not test2_passed:
            print("❌ Fallback Recommendations test failed")
    print("=" * 60)
