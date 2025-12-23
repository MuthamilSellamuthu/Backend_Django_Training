from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client.school
students_collection = db.students


def add_student(name, age):
    student = {
        "name": name,
        "age": age
    }
    students_collection.insert_one(student)
    return student


def get_students():
    return list(students_collection.find({}, {"_id": 0}))


def get_by_name(name):
    return students_collection.find_one({"name": name}, {"_id": 0})


def update_student(name, new_age):
    students_collection.update_one(
        {"name": name},
        {"$set": {"age": new_age}}
    )
    return {"message": "data updated"}


def student_delete(name):
    students_collection.delete_one({"name": name})
    return {"message": "data deleted"}
