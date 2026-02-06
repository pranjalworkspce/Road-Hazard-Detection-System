#!/usr/bin/env python3

import requests
import sys
import json
import os
from datetime import datetime
from io import BytesIO
import tempfile

class CivicGuardAPITester:
    def __init__(self, base_url=None):
        self.base_url = base_url or os.getenv("CIVICGUARD_BASE_URL", "http://localhost:8000")
        self.api_url = f"{self.base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
            print(f"✅ {name} - PASSED")
        else:
            print(f"❌ {name} - FAILED: {details}")
        
        self.test_results.append({
            "test": name,
            "success": success,
            "details": details
        })

    def run_test(self, name, method, endpoint, expected_status, data=None, files=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {}
        
        if files is None:
            headers['Content-Type'] = 'application/json'

        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=30)
            elif method == 'POST':
                if files:
                    response = requests.post(url, data=data, files=files, timeout=30)
                else:
                    response = requests.post(url, json=data, headers=headers, timeout=30)

            success = response.status_code == expected_status
            
            if success:
                print(f"   Status: {response.status_code} ✅")
                try:
                    response_data = response.json()
                    print(f"   Response keys: {list(response_data.keys()) if isinstance(response_data, dict) else 'Non-dict response'}")
                except:
                    print(f"   Response: {response.text[:100]}...")
            else:
                print(f"   Status: {response.status_code} (expected {expected_status}) ❌")
                print(f"   Response: {response.text[:200]}...")

            self.log_test(name, success, f"Status {response.status_code}, expected {expected_status}")
            return success, response.json() if success and response.text else {}

        except Exception as e:
            error_msg = f"Request failed: {str(e)}"
            print(f"   Error: {error_msg} ❌")
            self.log_test(name, False, error_msg)
            return False, {}

    def test_root_endpoint(self):
        """Test API root endpoint"""
        return self.run_test("API Root", "GET", "", 200)

    def test_analytics_endpoint(self):
        """Test analytics endpoint"""
        success, response = self.run_test("Analytics", "GET", "analytics", 200)
        if success and response:
            required_fields = ['total_detections', 'by_type', 'recent_alerts', 'active_cameras', 'today_detections']
            missing_fields = [field for field in required_fields if field not in response]
            if missing_fields:
                self.log_test("Analytics Fields Check", False, f"Missing fields: {missing_fields}")
                return False
            else:
                self.log_test("Analytics Fields Check", True)
        return success

    def test_detections_endpoint(self):
        """Test detections endpoint"""
        return self.run_test("Get Detections", "GET", "detections", 200)

    def test_cameras_endpoint(self):
        """Test cameras endpoint"""
        return self.run_test("Get Cameras", "GET", "cameras", 200)

    def test_alerts_endpoint(self):
        """Test alerts endpoint"""
        return self.run_test("Get Alerts", "GET", "alerts", 200)

    def test_map_data_endpoint(self):
        """Test map data endpoint"""
        return self.run_test("Map Data", "GET", "map-data", 200)

    def test_create_camera(self):
        """Test camera creation"""
        camera_data = {
            "name": f"TEST-CAM-{datetime.now().strftime('%H%M%S')}",
            "location": "Test Location",
            "gps_lat": 23.0225,
            "gps_lng": 72.5714
        }
        success, response = self.run_test("Create Camera", "POST", "cameras", 200, camera_data)
        if success and response:
            self.created_camera_id = response.get('id')
            print(f"   Created camera ID: {self.created_camera_id}")
        return success

    def test_image_detection(self):
        """Test image detection with mock file"""
        try:
            # Create a simple test image file
            import PIL.Image
            import numpy as np
            
            # Create a simple RGB image
            img_array = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
            img = PIL.Image.fromarray(img_array)
            
            # Save to bytes
            img_bytes = BytesIO()
            img.save(img_bytes, format='JPEG')
            img_bytes.seek(0)
            
            files = {'file': ('test_image.jpg', img_bytes, 'image/jpeg')}
            data = {
                'camera_id': 'TEST-CAM-001',
                'location': 'Test Detection Location'
            }
            
            success, response = self.run_test("Image Detection", "POST", "detect", 200, data, files)
            
            if success and response:
                required_fields = ['id', 'filename', 'detections', 'processing_time_ms', 'timestamp']
                missing_fields = [field for field in required_fields if field not in response]
                if missing_fields:
                    self.log_test("Detection Response Fields", False, f"Missing fields: {missing_fields}")
                else:
                    self.log_test("Detection Response Fields", True)
                    # Check if detections array has proper structure
                    if response.get('detections') and len(response['detections']) > 0:
                        detection = response['detections'][0]
                        det_fields = ['x1', 'y1', 'x2', 'y2', 'confidence', 'class_name', 'hazard_type']
                        missing_det_fields = [field for field in det_fields if field not in detection]
                        if missing_det_fields:
                            self.log_test("Detection Object Fields", False, f"Missing detection fields: {missing_det_fields}")
                        else:
                            self.log_test("Detection Object Fields", True)
                            self.created_detection_id = response.get('id')
                            print(f"   Created detection ID: {self.created_detection_id}")
            
            return success
            
        except ImportError:
            # Fallback: try with a simple text file (should fail gracefully)
            print("   PIL not available, testing with invalid file...")
            files = {'file': ('test.txt', BytesIO(b'test content'), 'text/plain')}
            success, response = self.run_test("Image Detection (Invalid File)", "POST", "detect", 400, {}, files)
            return True  # Expected to fail with 400, so this is actually success
        except Exception as e:
            self.log_test("Image Detection", False, f"Test setup failed: {str(e)}")
            return False

    def test_send_alert(self):
        """Test sending alert (without actual SMS/Email since no API keys)"""
        if not hasattr(self, 'created_detection_id') or not self.created_detection_id:
            print("   Skipping alert test - no detection ID available")
            return True
            
        alert_data = {
            "hazard_id": self.created_detection_id,
            "recipient_email": "test@example.com",
            "send_email": True,
            "send_sms": False
        }
        
        # This should succeed but not actually send email (no API key)
        success, response = self.run_test("Send Alert", "POST", "alerts", 200, alert_data)
        
        if success and response:
            required_fields = ['id', 'hazard_id', 'hazard_type', 'location', 'sent_via', 'status']
            missing_fields = [field for field in required_fields if field not in response]
            if missing_fields:
                self.log_test("Alert Response Fields", False, f"Missing fields: {missing_fields}")
            else:
                self.log_test("Alert Response Fields", True)
                # Check that status reflects no API keys available
                if response.get('status') == 'failed' and not response.get('sent_via'):
                    self.log_test("Alert Status (No API Keys)", True, "Correctly failed due to missing API keys")
                elif response.get('status') == 'sent':
                    self.log_test("Alert Status", True, "Alert marked as sent")
        
        return success

def main():
    print("🚀 Starting CivicGuard API Testing...")
    print("=" * 60)
    
    tester = CivicGuardAPITester()
    
    # Test all endpoints
    tests = [
        tester.test_root_endpoint,
        tester.test_analytics_endpoint,
        tester.test_detections_endpoint,
        tester.test_cameras_endpoint,
        tester.test_alerts_endpoint,
        tester.test_map_data_endpoint,
        tester.test_create_camera,
        tester.test_image_detection,
        tester.test_send_alert
    ]
    
    print(f"\n📋 Running {len(tests)} test suites...")
    
    for test in tests:
        try:
            test()
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {str(e)}")
            tester.log_test(test.__name__, False, f"Test crashed: {str(e)}")
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    print(f"Total Tests: {tester.tests_run}")
    print(f"Passed: {tester.tests_passed}")
    print(f"Failed: {tester.tests_run - tester.tests_passed}")
    print(f"Success Rate: {(tester.tests_passed/tester.tests_run*100):.1f}%" if tester.tests_run > 0 else "0%")
    
    # Print failed tests
    failed_tests = [result for result in tester.test_results if not result['success']]
    if failed_tests:
        print(f"\n❌ FAILED TESTS ({len(failed_tests)}):")
        for test in failed_tests:
            print(f"   • {test['test']}: {test['details']}")
    
    print("\n🏁 Testing completed!")
    
    return 0 if tester.tests_passed == tester.tests_run else 1

if __name__ == "__main__":
    sys.exit(main())