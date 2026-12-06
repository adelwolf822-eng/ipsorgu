import os
import urllib.request as urllib2
import json

while True:
    ip=input("IP adresin ne aq?: ")
    url="http://ip-api.com/json/"
    response=urllib2.urlopen(url+ip)
#     print(response)
    data=response.read()
#     print(data)
    values=json.loads(data)
#     print(values)
    
    print("IP: "+values["query"])
    print("Şehir: "+values["city"])
    print("ISP: "+values["isp"])
    print("Ülke: "+values["country"])
    print("Region: "+values["region"])
    print("Zaman aralığı: "+values["timezone"])
    break