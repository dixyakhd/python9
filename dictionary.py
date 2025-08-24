marks={
"science":90,
"maths":80,
"english":70,
"social":60,
"nepali":50
}
# update
# print(marks["science"])
# marks["science"]=95
# print(marks)

# # add a new key Value
# marks["EPH"]=95
# print marks

# # remove
# marks.pop("science")
# print(marks)

# for subject in marks:
#     print(marks[subject])

student=[
    {
        "id":1,
        "name":"sudip",
        "age":20
    },
     {
        "id":2,
        "name":"shyam",
        "age":30
    },
     {
        "id":3,
        "name":"ram",
        "age":32
     }
]
for x in range(len(student)):
    print(student[x]["name"])
