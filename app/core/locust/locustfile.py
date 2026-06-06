from locust import HttpUser , task ,between

class QuickstartUser(HttpUser):
    wait_time = between(1,2)

    def on_start(self):
        response = self.client.post("/login",json={
            "username":"erfan",
            "password":"12345",
        })
        access = response.json()["access_token"]
        self.client.headers = {"Authorization":f"Bearer {access}"}



    @task
    def tasks_list(self):
        self.client.get("/tasks")
    
    @task
    def fetch_weather(self):
        self.client.get("/fetch-current-weather")

    @task
    def not_found(self):
        self.client.get("/not-found")