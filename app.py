from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import predict_output,model,MODEL_VERSION
from schema.prediction_response import PredictionResponse
app = FastAPI()


#human readable endpoint to check if the api is working fine or not        
@app.get('/')
def home():
    return {'message': 'Welcome to the Insurance Premium Prediction API'}

#machine readable endpoint to check if the api is working fine or not for aws wnd points like elastic load balancer, kubernetes liveness probe, etc
@app.get('/health')
def health_check():
    return {
        'status': 'OK',
        'version': MODEL_VERSION,
        'model_load':model is not None 
        #if model is loaded which wil become model is not noen which mans its true else if its not loaded it will show none which means false
    }

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:

        prediction = predict_output(user_input)

        return JSONResponse(status_code=200, content={'response': prediction})
         
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})






