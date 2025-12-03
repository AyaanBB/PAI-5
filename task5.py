import json
try:
    d={'Ali':23,'Saad':24,'Salman':15,'Shams':25,'Sadiq':46,'Hammad':23}
    with open('data.json','w') as f:
        json.dump(d,f)
    with open('data.json','r') as f:
        x=json.load(f)
    m=max(x.values())
    print([k for k,v in x.items() if v==m])
except Exception as e:
    print(e)