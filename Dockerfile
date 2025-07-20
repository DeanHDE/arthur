FROM ubuntu:latest



# Install Python and pip
RUN apt-get update && \
    apt-get install -y python3 python3-pip python3-venv bash && \
    apt-get clean

RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN pip install uv
COPY requirements.txt .
RUN uv pip install -r requirements.txt

WORKDIR /app
COPY . /app