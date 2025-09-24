import os
from supabase import create_client
from dotenv import load_dotenv
from collections import Counter, defaultdict
from datetime import datetime, timedelta

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb = create_client(url, key)

# top 5 most borrowed books
def top_5_books():
    borrow_records = sb.table("borrow_records").select("*").execute().data
    if not borrow_records:
        return []

    book_counter = Counter(r["book_id"] for r in borrow_records)

    books = sb.table("books").select("*").execute().data
    books_dict = {b["book_id"]: b for b in books}

    combined = [
        {
            "book_id": book_id,
            "title": books_dict.get(book_id, {}).get("title", "Unknown"),
            "author": books_dict.get(book_id, {}).get("author", "Unknown"),
            "borrow_count": count
        }
        for book_id, count in book_counter.items()
    ]

    return sorted(combined, key=lambda x: x["borrow_count"], reverse=True)[:5]


# overdue books (>14 days)
def overdue_members():
    borrow_records = sb.table("borrow_records").select("*").execute().data
    members = sb.table("members").select("*").execute().data
    members_dict = {m["member_id"]: m for m in members}

    overdue = []
    fourteen_days_ago = datetime.utcnow() - timedelta(days=14)

    for r in borrow_records:
        if r["return_date"] is None:
            borrow_date = datetime.fromisoformat(r["borrow_date"].replace("Z", "+00:00"))
            if borrow_date < fourteen_days_ago:
                member = members_dict.get(r["member_id"], {})
                overdue.append({
                    "member_id": r["member_id"],
                    "member_name": member.get("name", "Unknown"),
                    "book_id": r["book_id"],
                    "borrow_date": borrow_date.isoformat()
                })

    return overdue


# total books borrowed per member
def books_per_member():
    borrow_records = sb.table("borrow_records").select("*").execute().data
    members = sb.table("members").select("*").execute().data
    members_dict = {m["member_id"]: m for m in members}

    count_per_member = defaultdict(int)
    for r in borrow_records:
        count_per_member[r["member_id"]] += 1

    result = []
    for member_id, count in count_per_member.items():
        member_name = members_dict.get(member_id, {}).get("name", "Unknown")
        result.append({"member_id": member_id, "member_name": member_name, "total_borrowed": count})

    return sorted(result, key=lambda x: x["total_borrowed"], reverse=True)
