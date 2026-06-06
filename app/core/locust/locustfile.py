from locust import HttpUser , task ,between

class QuickstartUser(HttpUser):
    wait_time = between(1,2)

    @task
    def tasks_list(self):
        self.client.get("/tasks")
    
    @task
    def fetch_weather(self):
        self.client.get("/fetch-current-weather")

    @task
    def not_found(self):
        self.client.get("/not-found")