# Use a small Python image to keep the container lightweight
FROM python:3.11-slim

# set working directory inside container
WORKDIR /app

# copy source code and requirements file
COPY . /app/

# install dependencies without caching to reduce image size
RUN pip install --no-cache-dir -r requirements.txt

# expose ports for FastAPI (8000) and Streamlit (8501)
EXPOSE 8000 8501

# launch both services in a single container; a more robust
# production setup would use separate containers or a process manager
CMD ["bash", "-c", \
    "uvicorn main:app --host 0.0.0.0 --port 8000 & \
     streamlit run app.py --server.port 8501 --server.address 0.0.0.0"]
