import base64, plistlib, re, sys
d = plistlib.load(open(sys.argv[1], 'rb'))['FairPlayKeyData'].decode()
s = base64.b64decode(re.search(r'R-(.*)-E', d.replace('\n','')).group(1))
open('IC-Info.sisv', 'wb').write(s)
