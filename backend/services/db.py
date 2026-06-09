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
        url = f"{self.url}/rest/v1/tasks?select=*&order=created_at.desc"
        if category:
            safe_category = urllib.parse.quote(str(category))
            url += f"&category=eq.{safe_category}"
        res = requests.get(url, headers=self.headers)
        if not res.ok:
            print(f"Supabase Get Tasks Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def complete_task(self, task_id: str):
        safe_task_id = urllib.parse.quote(str(task_id))
        res = requests.patch(f"{self.url}/rest/v1/tasks?id=eq.{safe_task_id}", headers=self.headers, json={"status": "completed"})
        if not res.ok:
            print(f"Supabase Complete Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
 
    def update_task(self, task_id: str, update_data: dict):
        safe_task_id = urllib.parse.quote(str(task_id))
        res = requests.patch(f"{self.url}/rest/v1/tasks?id=eq.{safe_task_id}", headers=self.headers, json=update_data)
        if not res.ok:
            print(f"Supabase Update Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
 
    def delete_task(self, task_id: str):
        safe_task_id = urllib.parse.quote(str(task_id))
        res = requests.delete(f"{self.url}/rest/v1/tasks?id=eq.{safe_task_id}", headers=self.headers)
        if not res.ok:
            print(f"Supabase Delete Task Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def get_pending_tasks_with_deadlines(self):
        url = f"{self.url}/rest/v1/tasks?status=eq.pending&deadline=not.is.null&select=*"
        res = requests.get(url, headers=self.headers)
        if not res.ok:
            print(f"Supabase Tasks with Deadlines Error: {res.text}")
        res.raise_for_status()
        return res.json()
        
    def check_reminder_sent(self, task_id, interval_type):
        safe_task_id = urllib.parse.quote(str(task_id))
        safe_interval_type = urllib.parse.quote(str(interval_type))
        res = requests.get(f"{self.url}/rest/v1/reminders?task_id=eq.{safe_task_id}&interval_type=eq.{safe_interval_type}&status=eq.sent&select=*", headers=self.headers)
        res.raise_for_status()
        return res.json()
        
    def insert_reminder(self, reminder_data):
        res = requests.post(f"{self.url}/rest/v1/reminders", headers=self.headers, json=reminder_data)
        if not res.ok:
            print(f"Supabase Reminder Error: {res.text}")
        res.raise_for_status()
        return res.json()

db_client = SupabaseRESTClient()
