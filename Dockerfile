FROM python:3.11.0

WORKDIR /app

COPY . /app

RUN pip install -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "src.API.api:app", "--host", "0.0.0.0", "--port", "8000"] 

# now use localhost:8000/docs to see api
# , repesent space in terminal