import os, sys, random, datetime, json
print(os.getcwd(), sys.version.split()[0], random.randint(1,3), datetime.date.today(), json.dumps({"a":1}))
