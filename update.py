import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url,key)

def update_book_stock(book_id, new_stock):
    return sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute().data

def update_member_email(member_id, new_email):
    return sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute().data
