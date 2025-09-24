import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url,key)

def list_books():
    resp = sb.table("books").select("*").execute()
    return resp.data

def search_books(keyword):
    resp = sb.table("books").select("*").ilike("title", f"%{keyword}%").execute()
    return resp.data

def member_details(member_id):
    member = sb.table("members").select("*").eq("member_id", member_id).execute().data
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).execute().data
    return {"member": member, "borrowed_books": borrowed}