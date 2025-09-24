import os
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb = create_client(url, key)

def borrow_book(member_id, book_id):
    # checking book info
    book = sb.table("books").select("*").eq("book_id", book_id).execute().data
    if not book or book[0]["stock"] < 1:
        return {"error": "Book not available"}
    
    old_stock = book[0]["stock"]
    new_stock = old_stock - 1

    # reduce stock
    sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute()

    try:
        sb.table("borrow_records").insert({
            "member_id": member_id,
            "book_id": book_id
        }).execute()
        return {"success": f"Book {book_id} borrowed by member {member_id}"}
    except:
        sb.table("books").update({"stock": old_stock}).eq("book_id", book_id).execute()
        return {"error": "Borrow record failed, stock restored"}
