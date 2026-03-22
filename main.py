from fastapi import FastAPI
from mysite.api import (user, city, property, district, predict_prece)
import uvicorn
from mysite.admin.setup import setup_admin



house_app = FastAPI()
house_app.include_router(user.user_router)
house_app.include_router(city.city_router)
house_app.include_router(property.property_router)
house_app.include_router(district.district_router)
house_app.include_router(predict_prece.predict_router)
setup_admin(house_app)






if __name__ == '__main__':
    uvicorn.run(house_app, host="127.0.0.1", port=8000)