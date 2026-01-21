from locust import HttpUser, task, between , constant

class EventsUser(HttpUser):
    wait_time = constant(0.1)

    @task
    def view_events(self):
        self.client.get("/events?user=locust_user")
