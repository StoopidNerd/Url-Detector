import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle 
from feature_extraction import extraction 
data=pd.read_csv(r"D:\Python\ML Projects\URL Detector\phishing_url.csv")
print(data.head())
y=data["label"]
X=[]
for u in data["url"]:
    X.append(extraction(u))
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.2) #model learns pattern
model=LogisticRegression()
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
print("Accuracy:",accuracy_score(y_test,y_pred))
pickle.dump(model,open("model.pkl","wb"))