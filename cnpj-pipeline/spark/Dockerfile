FROM apache/spark:3.5.1

USER root
RUN apt-get update && apt-get install -y python3-pip

COPY requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

USER spark