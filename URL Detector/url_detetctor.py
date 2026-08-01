from feature_extraction import extraction
import pickle
url=input("Enter url:")
model=pickle.load(open("model.pkl","rb"))
features=[extraction(url)]
prediction=model.predict(features)
if prediction[0]==1:
    print("PHISHING!")
else:
    print("SAFE!")
prob=model.predict_proba(features)
print("Confidence:",max(prob[0]))
