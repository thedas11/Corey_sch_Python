# # import requests
# # import json
# # headers = {
# #     "Content-Type": "application/json"
# # }
# # payload = {
# #     "api_key": "da5981dca4fdc96fa2211cc65d3083ef92e4f8f404e80970531ff76f2e7f1f428817a51cfca134526f60709fbaa171b3951da4f767e0ac8f8eb8936b4447bfdd",
# #     "datasetKey":"9e5ec0a3efff7589bac396ef7dbe143a7d88b50eaeb3349aebbe66448e52d0e5297ec69369c3fe0e20dda48596685ca2a630bab25d694aaa78fad2b4f1eb585d",
# # }
# # r = requests.post('https://veedalifesciences.darwinbox.in/masterapi/employee', json = payload, headers=headers,  auth=("DB0002", "Pass@123"))

# # # print(dir(r))
# # print(r.request.body)
# # print(r.status_code)
# # print(r.json())

# import requests
# import json
# import datetime

# url = "https://veedalifesciences.darwinbox.in/masterapi/employee"

# # timeToday = datetime.datetime.now() - datetime.timedelta(days = 1)
# # timeToday = datetime.datetime.today()

# # print(timeToday)

# payload = json.dumps({
#   "api_key": "9fb5c6667fdb2582d24a3be1c498581bc1b448e1524ddf2b94a1c965a83b1e6be618c048c5ea1197a095d8d79a1c546a28fd77dced453b6924cf78720ec667b6",
#   "datasetKey": "9e5ec0a3efff7589bac396ef7dbe143a7d88b50eaeb3349aebbe66448e52d0e5297ec69369c3fe0e20dda48596685ca2a630bab25d694aaa78fad2b4f1eb585d"
# })
# headers = {
#   'Content-Type': 'application/json',
#   'Authorization': 'Basic REIwMDAyOlBhc3NAMTIz',
# }

# response = requests.request("POST", url, headers=headers, data=payload)
# print(response)

# data = response.json()

# if response.status_code == 200:
#     data = response.json()
#     if "employee_data" in data:
#         print(data["employee_data"][0]["first_name"])
   

import requests
import json

url = "https://hester.stage.darwinbox.io/importapi/importdata"

payload = json.dumps({
  "api_key": "c17b4b53b30267c0e88ced7b51748651b9605ff80da85ee278e1ef4eb45c3ea34f3dd65babd93acbe02c5ae1e8cc07dba490220dea5be762807248a0ef715809",
  "import_id": "leaveadjustmentbalance",
  "import_data": [
    {
      "user_email": "manoj.h@hester.in",
      "leave_name": "LPVY_6 (Sale)",
      "year": "2026",
      "reason": "Marriage",
      "final_balance": "20"
    }
  ]
})
headers = {
  'Content-Type': 'application/json',
  'Authorization': 'Basic MzA3MDpQYXNzQDEyMw==',
  'Cookie': '__cf_bm=9l4FDVryp9YxxP6eOpZxblQUnMa03yE6_Amg3yXsNQI-1780513413.2040565-1.0.1.1-hyhqU7aG9nDte59JwjUdzg4iGU2Q89qkNSOdVlplsAbUNpbvN4v87yNxSR8Hi27r9bxZ7ptqurbFgoru00QRDv87GZvQn3Z_fH5r9XqsI5E7qxiQE5t4ytwnJDoWyUes; session=8dc0132b38139fc777958c28a5d852f1'
}

response = requests.request("POST", url, headers=headers, data=payload)
print(response.status_code)

data = response.json()

print(data["data"])




