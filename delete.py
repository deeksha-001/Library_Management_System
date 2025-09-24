import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url,key)

def delete_member(member_id: int):
    active_borrows = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute().data
    if active_borrows:
        return None
    return sb.table("members").delete().eq("member_id", member_id).execute().data

def delete_book(book_id: int):
    active_borrows = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute().data
    if active_borrows:
        return None
    return sb.table("books").delete().eq("book_id", book_id).execute().data
