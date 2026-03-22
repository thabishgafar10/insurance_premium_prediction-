#set working directory
FROM python:3.11-slim

# copy requirements and install dependencies
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt

#copy the rest of the code
COPY . .

# expose the application port
EXPOSE 8000

#command to start Fast API application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]