FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --require-hashes -r requirements.txt
COPY aggregate.py consume.py lab-client.py crash-after-state.py ./
ENV PYTHONUNBUFFERED=1
CMD ["python", "consume.py"]
