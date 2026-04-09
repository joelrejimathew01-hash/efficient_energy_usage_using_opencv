# import paho.mqtt.client as paho
# def on_subscribe(client, userdata, mid, granted_qos):
#         print("Subscribed: "+str(mid)+" "+str(granted_qos))

# def on_message(client, userdata, msg):
#     try:
   
#         eval=msg.payload.decode("utf-8")
#         ecglist=eval.split(",")
        
   
#     except Exception as e:
#         print(e)
#         print(" no  data")
    
    
    
#     print(msg.topic+" "+str(msg.qos)+" "+str(msg.payload))
# client0 = paho.Client()
# client0.on_subscribe = on_subscribe
# client0.on_message = on_message
# client0.connect("broker.hivemq.com", 1883)
# client0.subscribe("emanage", qos=1)
# client0.loop_start()



Eusage=0
Ewaste=0

r1oc=0
r2oc=0
r1fl="00"
r2fl="00"


eval="230,1,9,0.000013,000,000"
elist=eval.split(",")
eusage=elist[3]
room1=elist[4]
room2=elist[5]

room1oc=int(room1[0])
room2oc=int(room2[0])

if(room1oc==0 or room2oc==0):
    Ewaste=Ewaste+float(eusage)
    Eusage=Eusage+float(eusage)
else:
    Eusage=Eusage+eusage

r1fl=room1[1:]
r2fl=room2[1:]

print(Eusage)
print(Ewaste)
print(r1fl)
print(r2fl)