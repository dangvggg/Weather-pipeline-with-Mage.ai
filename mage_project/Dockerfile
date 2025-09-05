FROM python:3.9-slim


# WORKDIR /home/src

# COPY D:/code/mage/mage/requirements.txt . 

# RUN pip install -r requirements.txt 

RUN pip install minio

RUN pip install mage-ai 

# COPY . .

EXPOSE 6789

CMD ["mage", "start", "server"]
