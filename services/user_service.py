from db.database import user_collection

def create_user(data):
    user = data.dict()
    result = user_collection.insert_one(user)
    user["_id"] = str(result.inserted_id)
    return user


def get_users():
    users = list(user_collection.find({}, {"_id": 0}))
    return users


def delete_user(email):
    user_collection.delete_one({"email": email})
    return {"message": "deleted"}


def update_user(email, data):
    user_collection.update_one(
        {"email": email},
        {"$set": data.dict()}
    )
    return {"message": "updated"}