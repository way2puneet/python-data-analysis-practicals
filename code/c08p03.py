import pandas as pd

email = pd.Series(["ravi.k@gmail.com", "sita@yahoo.co.in",
                   "arun.rao@gmail.com", "priya@apsrtc.in"])
result = pd.DataFrame({"email": email,
                       "gmail": email.str.contains("gmail"),
                       "starts_s": email.str.startswith("s"),
                       "ends_in": email.str.endswith(".in"),
                       "at_position": email.str.find("@"),
                       "length": email.str.len()})
print(result)
print()
print(email[email.str.contains("GMAIL", case=False)])
