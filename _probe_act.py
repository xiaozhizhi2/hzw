import requests
CU='http://172.17.9.192:9213/enetxus/cu-sdwan/v2'
for p in ['actuator','actuator/loggers','actuator/health','../actuator','actuator/info']:
    try:
        r=requests.get(f'{CU}/{p}',timeout=10)
        print(p,r.status_code,r.text[:120])
    except Exception as e: print(p,'err')
