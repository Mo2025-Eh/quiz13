from pymongo import MongoClient
import json
from pprint import pprint



class file:
    def __init__(self,file_path,file_mode):
        self.file_path=file_path
        self.file_mode=file_mode
        self.file_object=None
    def __enter__(self):
        self.file_object=open(self.file_path,self.file_mode)
        return self.file_object
    def __exit__(self,*exc):
        if self.file_object:
            self.file_object.close()
#----------------------------------------------------------------------
def read_json_file(file_name):
      try:
          with file(file_name,'r') as file1:
              return json.load(file1)
      except:
          print("Error")
#---------------------------------------------------

def connection():
    try:
       client = MongoClient("mongodb://127.0.0.1:27017/")
       return client
    except:
        print("Error")
# -------------------------------------------------------
def create_Database(client,database_name):
      return client[database_name]
        
# ----------------------------------------------------
def create_collection(db,collection_name):
    try:
         return db[collection_name]   
    except:
         print("Error")
# -----------------------------------------------------
def add_student(collection,students):
    try:
        collection.insert_many(students)
        print("insert is successful")
    except:
        print("Error")
# ---------------------------------


client=connection()
db=create_Database(client,'students')
collection=create_collection(db,'score')
# data=read_json_file("score_information.json")
# add_student(collection,data)
# for doc in collection.find():
#     print(doc)


# result = collection.aggregate([
#     {
#         "$unwind": "$scores"
#     },
#     {
#         "$match": {
#             "scores.type": "exam",
#             "scores.score": {"$gt": 50}
#         }
#     }
# ])

# for student in result:
#     pprint(student)
# --------------------------------------------------------------------
# result2= collection.find({'course_Code':16})
# for res in result2:
#     pprint(res)
# --------------------------------------------------
# result3= collection.aggregate([
#    { "$unwind":"$scores"},
#    {
#        "$match":{
#            "course_Code":28,
#            "scores.type":"homework",
#            "scores.score":{'$lt':20}
#                 }
#    }


# ])
                               
# for ress in result3:
#     pprint(ress)
# ------------------------------------------------------------------
# result4 = collection.update_many(
#     {
#         "scores": {
#             "$elemMatch": {
#                 "type": "exam",
#                 "score": 0
#             }
#         }
#     },
#     {
#         "$set": {
#             "scores.$[elem].score": 10
#         }
#     },
#     array_filters=[
#         {
#             "elem.type": "exam",
#             "elem.score": 0
#         }
#     ]
# )

# for ress4 in collection.find({
#     "scores": {
#         "$elemMatch": {
#             "type": "exam",
#             "score": 10
#         }
#     }
# }):
#     pprint(ress4)
# -----------------------------------------------------
result5 = collection.update_many(
   { "scores":{"$elemMatch":{
       "type":"exam",
       "score":{"$gt":90}
   }}    },
   {
       "$set":{
           "grade":"A"
       }
   }
)

for result5 in collection.find(
    {
        "scores": {
            "$elemMatch": {
                "type": "exam",
                "score": {"$gt": 90}
            }
        },
        "_id": 0
    }
):
    pprint(result5)   
with open("results.json", "w", encoding="utf-8") as file:
    json.dump(result5, file, ensure_ascii=False, indent=4)




