import os
from supabase import create_client
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb = create_client(url, key)

def return_book(record_id: int):
    record = sb.table("borrow_records").select("*").eq("record_id", record_id).execute().data
    if not record or record[0]["return_date"]:
        return {"error": "Invalid record or already returned"}
    
    book_id = record[0]["book_id"]

    # update date
    try:
        sb.table("borrow_records")\
          .update({"return_date": datetime.utcnow().isoformat()})\
          .eq("record_id", record_id).execute()

        # increase stock by 1
        book = sb.table("books").select("*").eq("book_id", book_id).execute().data
        old_stock = book[0]["stock"]
        sb.table("books").update({"stock": old_stock + 1}).eq("book_id", book_id).execute()

        return {"success": f"Book {book_id} returned successfully"}
    except:
        return {"error": "Failed to return book"}
