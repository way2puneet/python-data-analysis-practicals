import pandas as pd

students = pd.DataFrame({"full_name": ["Ravi Kumar", "Sita Devi",
                                       "Arun Rao"],
                         "email": ["ravi.k@gmail.com", "sita@yahoo.co.in",
                                   "arun.rao@gmail.com"]})

print(students["full_name"].str.split(" "))
print()

students[["first", "last"]] = students["full_name"].str.split(" ",
                                                              expand=True)
students[["user", "domain"]] = students["email"].str.split("@",
                                                           expand=True)
students["listed_as"] = students["last"].str.cat(students["first"],
                                                 sep=", ")
print(students[["first", "last", "user", "domain", "listed_as"]])
