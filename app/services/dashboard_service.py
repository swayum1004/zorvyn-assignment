from app.config.db import db

records_collection = db["records"]

def get_summary(user):
    pipeline = [
        {"$match": {"user_id": user["_id"]}},
        {
            "$group": {
                "_id": "$type",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    result = list(records_collection.aggregate(pipeline))

    income = 0
    expense = 0

    for r in result:
        if r["_id"] == "income":
            income = r["total"]
        elif r["_id"] == "expense":
            expense = r["total"]

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }
def get_category_breakdown(user):
    pipeline = [
        {"$match": {"user_id": user["_id"]}},
        {
            "$group": {
                "_id": "$category",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    result = list(records_collection.aggregate(pipeline))

    return [
        {"category": r["_id"], "total": r["total"]}
        for r in result
    ]
def get_monthly_trends(user):
    pipeline = [
        {"$match": {"user_id": user["_id"]}},
        {
            "$group": {
                "_id": {
                    "year": {"$year": "$date"},
                    "month": {"$month": "$date"}
                },
                "total": {"$sum": "$amount"}
            }
        },
        {"$sort": {"_id.year": 1, "_id.month": 1}}
    ]

    result = list(records_collection.aggregate(pipeline))

    return [
        {
            "year": r["_id"]["year"],
            "month": r["_id"]["month"],
            "total": r["total"]
        }
        for r in result
    ]