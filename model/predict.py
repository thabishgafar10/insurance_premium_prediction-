import pickle
import pandas as pd

# import the ml model
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

#ML flow
MODEL_VERSION = '1.0.0'

#get the class labels from the model(important for matching probabilites to class names)
class_labels=model.classes_.tolist()

def predict_output(user_input:dict):

    df =pd.DataFrame([user_input])

    
    predicted_class=model.predict(df)[0]

    probabilities=model.predict_proba(df)[0]    
    confidence=max(probabilities)

    class_probs=dict(zip(class_labels, map(lambda p:round(p,4), probabilities)))

    return {
        "predicted_class": predicted_class,
        "confidence": confidence,
        "class_probabilities": class_probs
    }

    