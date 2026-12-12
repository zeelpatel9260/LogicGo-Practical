First create virtual enviroment and activate it in CMD or Powershell by writing .venv/Scripts/activate
Download depedency using command "pip install -r requirements.txt"
To run application first go into app folder in CMD using command "cd backend\app" and run app using command "uvicorn main:app --reload"

There are only two endpoints or api working.
First api is "POST /api/v1/products" ![postman image](image.png)
Second api is "POST /api/v1/products/{id}/reviews" ![postman image](image-1.png)

AI converstion link:
https://chatgpt.com/share/6b1d3936-0010-83ee-a93c-77359c58d507