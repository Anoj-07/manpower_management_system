from locust import HttpUser, task, between
import random


class CompanyUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def create_company(self):
        payload = {
            "name": f"Test Company {random.randint(1, 1000000)}",
            "address": "Kathmandu, Nepal",
            "country": "0919c3a5-f548-4f64-af85-6f2c380ed250",
        }

        with self.client.post(
            "/v1/api/apps/books/companies/",
            json=payload,
            name="Create Company",
            catch_response=True,
        ) as response:
            print("STATUS:", response.status_code)
            print("RESPONSE:", response.text)

            if response.status_code in [200, 201]:
                response.success()
            else:
                response.failure(f"HTTP {response.status_code}: {response.text}")
