from tensorflow.keras.models import load_model
import numpy as np
import pickle
import pandas as pd
from itertools import cycle
import plotly.graph_objects as go
import plotly.express as px

import matplotlib.pyplot as plt
import numpy as np
models1=load_model('lstm1.h5')
scaler1=pickle.load(open('scaler1.pkl', 'rb'))
dfdat=pd.read_csv("energy_data.csv")
df1 = dfdat.tail(5)
print(df1)
energylist=df1['energy'].to_list()
datelist=df1['Date'].to_list()
lastval=energylist[-1]
lastdate=datelist[-1]

def testing_lstm(dtcnt):
    global energylist,datelist
    test_data =[[lastval]]
    test_data=scaler1.transform(np.array(test_data).reshape(-1,1))

    time_step=1
    x_input=test_data.reshape(1,-1)
    print(x_input)
    temp_input=list(x_input)
    #print(temp_input)
    temp_input=temp_input[0].tolist()
    print(len(temp_input))
    print(time_step)
    lst_output=[]
    n_steps=time_step
    i=0
    pred_days = dtcnt


    while(i<pred_days):
        if(len(temp_input)>time_step):
            x_input=np.array(temp_input[1:])
            x_input = x_input.reshape(1,-1)
            x_input = x_input.reshape((1, n_steps, 1))
            yhat = models1.predict(x_input, verbose=0)
            temp_input.extend(yhat[0].tolist())
            temp_input=temp_input[1:]
            # print(temp_input)
            lst_output.extend(yhat.tolist())
            i=i+1
        else:
            print('Hello')
            x_input = x_input.reshape((1, n_steps,1))
            yhat = models1.predict(x_input, verbose=0)
            temp_input.extend(yhat[0].tolist())
            lst_output.extend(yhat.tolist())
            i=i+1

    print("Out ", lst_output)           
    print("Output of predicted next days: ", len(lst_output))

    nextvalues=scaler1.inverse_transform(np.array(lst_output).reshape(-1,1))
    print(nextvalues)

    energynext=[]
    for i in nextvalues:
        energynext.append(i[0])

    print(energynext)

    

    


    from datetime import datetime, timedelta
    edatestr = datetime.strptime(lastdate, "%Y-%m-%d")

    # energynext=[0.0005740612603127957, 0.0005595496965646743, 0.0005572957478165627]
    allenergy=energylist+energynext
    print(edatestr)
    for i in range(1,(dtcnt+1)):
        nextday = edatestr + timedelta(days=i)
        nextday=nextday.strftime( "%Y-%m-%d")
        datelist.append(nextday)


    print(allenergy)
    print(datelist)
  
    

    x = np.array(datelist)
    y = allenergy
    plt.figure(figsize=(15,10))
    plt.plot(x, y)
    plt.xlabel("Date")
    plt.ylabel("Total energy consumption")
    plt.title("Date and energy consupmtion")
    plt.xticks(rotation=30)
    # plt.show()  # show first chart

    plt.savefig("result.png")
    
# testing_lstm(4,lastval)
