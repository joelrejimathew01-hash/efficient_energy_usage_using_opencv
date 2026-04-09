import cv2
import numpy as np

# Load Yolo
print("LOADING YOLO")
net = cv2.dnn.readNet("yolov3-tiny.weights", "yolov3-tiny.cfg")
classes = []
with open("coco.names", "r") as f:
    classes = [line.strip() for line in f.readlines()]
layer_names = net.getLayerNames()
# output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]
output_layers = [layer_names[i[0] - 1] for i in net.getUnconnectedOutLayers()]
colors = np.random.uniform(0, 255, size=(len(classes), 3))


import paho.mqtt.client as mqtt
def on_message(client, userdata, message):
    print ("Service ") ,str(message.payload.decode("utf-8"))
    
client1 = mqtt.Client() #create new instance
client1.on_message=on_message #attach function to callback
print("connecting to broker")
client1.connect("broker.hivemq.com", 1883, 60)
def sendloc(val):
    print("sending location!!!")
    client1.publish("Energymeter@123recive",val)


def detect_person(yimg):
    # yimg = cv2.resize(yimg, None, fx=0.7, fy=0.7)
    height, width, channels = yimg.shape

    # Detecting objects
    blob = cv2.dnn.blobFromImage(yimg, 0.00392, (416, 416), (0, 0, 0), True, crop=False)

    net.setInput(blob)
    outs = net.forward(output_layers)

    # Showing informations on the screen
    class_ids = []
    confidences = []
    boxes = []
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > 0.5:
                # Object detected
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                # Rectangle coordinates
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)

    indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
    font = cv2.FONT_HERSHEY_PLAIN
    for i in range(len(boxes)):
        if i in indexes:
            x, y, w, h = boxes[i]
            if(x>400):
                print("right region")
                sendloc("10")
            else:
                print("left region")
                sendloc("01")
            label = str(classes[class_ids[i]])
            color = colors[i]
            cv2.rectangle(yimg, (x-10, y-10), (x + w+20, y + h+20), color, 2)
            # crop_img = img[y-10:y + h+20, x-10:x + w+20]
            # cv2.imshow("cropped", crop_img)
            # cv2.waitKey(0)
            cv2.putText(yimg, label, (x, y-15), font, 1, color, 2)


    cv2.imshow("Image", yimg)
    cv2.waitKey(1)


cap = cv2.VideoCapture(0)
i = 0
 
while(cap.isOpened()):
    ret, frame = cap.read()
    frame=cv2.resize(frame,(1200,800))
    detect_person(frame)
 
cap.release()
cv2.destroyAllWindows()