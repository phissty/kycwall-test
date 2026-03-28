import random
import time

class MockSumsub:

    def create_applicant(self, user_id):

        return {
            "applicantId": f"applicant_{user_id}",
            "status": "pending"
        }

    def start_verification(self, user_id):

        time.sleep(1)

        result = random.choice([
            "APPROVED",
            "REJECTED",
            "PENDING"
        ])

        return {
            "user": user_id,
            "kyc_result": result
        }


sumsub = MockSumsub()