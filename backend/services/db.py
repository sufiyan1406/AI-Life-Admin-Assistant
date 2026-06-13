import requests
import urllib.parse
from config import settings

class SupabaseRESTClient:
    """A lightweight synchronous HTTP client for the Supabase REST API."""
    def __init__(self):
        self.url = settings.SUPABASE_URL.rstrip('/')
        self.headers = {
            "apikey": settings.SUPABASE_KEY,
            "Authorization": f"Bearer {settings.SUPABASE_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }

    def insert_task(self, task_data):
        res = requests.post(f"{self.url}/rest/v1/tasks", headers=self.headers, json=task_data)
        if not res.ok:
            print(f"Supabase Insert Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def get_all_tasks(self, category: str = None):
        url = f"{self.url}/rest/v1/tasks"
        params = {
            "select": "*",
            "order": "created_at.desc"
        }
        if category:
            params["category"] = f"eq.{category}"
        res = requests.get(url, headers=self.headers, params=params)
        if not res.ok:
            print(f"Supabase Get Tasks Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def complete_task(self, task_id: str):
        url = f"{self.url}/rest/v1/tasks"
        params = {"id": f"eq.{task_id}"}
        res = requests.patch(url, headers=self.headers, params=params, json={"status": "completed"})
        if not res.ok:
            print(f"Supabase Complete Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
 
    def update_task(self, task_id: str, update_data: dict):
        url = f"{self.url}/rest/v1/tasks"
        params = {"id": f"eq.{task_id}"}
        res = requests.patch(url, headers=self.headers, params=params, json=update_data)
        if not res.ok:
            print(f"Supabase Update Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
 
    def delete_task(self, task_id: str):
        url = f"{self.url}/rest/v1/tasks"
        params = {"id": f"eq.{task_id}"}
        res = requests.delete(url, headers=self.headers, params=params)
        if not res.ok:
            print(f"Supabase Delete Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def get_pending_tasks_with_deadlines(self):
        url = f"{self.url}/rest/v1/tasks"
        params = {
            "status": "eq.pending",
            "deadline": "not.is.null",
            "select": "*"
        }
        res = requests.get(url, headers=self.headers, params=params)
        if not res.ok:
            print(f"Supabase Tasks with Deadlines Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def check_reminder_sent(self, task_id, interval_type):
        url = f"{self.url}/rest/v1/reminders"
        params = {
            "task_id": f"eq.{task_id}",
            "interval_type": f"eq.{interval_type}",
            "status": "eq.sent",
            "select": "*"
        }
        res = requests.get(url, headers=self.headers, params=params)
        res.raise_for_status()
        return res.json()
        
    def insert_reminder(self, reminder_data):
        res = requests.post(f"{self.url}/rest/v1/reminders", headers=self.headers, json=reminder_data)
        if not res.ok:
            print(f"Supabase Reminder Error: {res.text}")
        res.raise_for_status()
        return res.json()

db_client = SupabaseRESTClient()
