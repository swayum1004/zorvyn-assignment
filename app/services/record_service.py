from app.config.db import db
from bson import ObjectId

records_collection = db["records"]

# CREATE
def create_record(data, user):
    record = {
        "user_id": user["_id"],
        "amount": data.amount,
        "type": data.type,
        "category": data.category,
        "date": data.date,
        "notes": data.notes
    }

    result = records_collection.insert_one(record)
    record["_id"] = str(result.inserted_id)

    return record


# GET (with filters)
def get_records(user, filters):
    query = {"user_id": user["_id"]}

    if filters.get("type"):
        query["type"] = filters["type"]

    if filters.get("category"):
        query["category"] = filters["category"]

    if filters.get("start_date") and filters.get("end_date"):
        query["date"] = {
            "$gte": filters["start_date"],
            "$lte": filters["end_date"]
        }

    records = list(records_collection.find(query))

    for r in records:
        r["_id"] = str(r["_id"])

    return records


# UPDATE
def update_record(record_id, data, user):
    record = records_collection.find_one({
        "_id": ObjectId(record_id),
        "user_id": user["_id"]
    })

    if not record:
        return None

    update_data = {k: v for k, v in data.dict().items() if v is not None}

    records_collection.update_one(
        {"_id": ObjectId(record_id)},
        {"$set": update_data}
    )

    return {"message": "Record updated"}


# DELETE
def delete_record(record_id, user):
    result = records_collection.delete_one({
        "_id": ObjectId(record_id),
        "user_id": user["_id"]
    })

    return {"deleted": result.deleted_count}