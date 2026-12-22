import pandas as pd

customers = pd.DataFrame({"name": ["Ravi", "Sita", "Arun", "Priya"],
                          "mobile": ["9848012345", "5848012345",
                                     "7702345678", "98480123"],
                          "email": ["ravi.k@gmail.com", "sita@ap.gov.in",
                                    "arun@yahoo.com", "priya@apsrtc.in"]})

customers["valid_mobile"] = customers["mobile"].str.match(r"[6-9]\d{9}$")
customers["govt_email"] = customers["email"].str.contains(r"\.gov\.in$")
print(customers)
print()
print(customers[customers["valid_mobile"]])
