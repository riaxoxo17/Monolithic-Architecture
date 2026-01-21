from locust import HttpUser, task, between , constant

class MyEventsUser(HttpUser):
    wait_time = constant(0.1)

    @task
    def view_my_events(self):
        self.client.get("/my-events?user=locust_user")
