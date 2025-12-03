# Parent Dockerfile https://github.com/docker-library/mongo/blob/982328582c74dd2f0a9c8c77b84006f291f974c3/3.0/Dockerfile
FROM mongo:8.0

COPY ./idm_mongo_data.tar.gz /data/db/

RUN tar -xf /data/db/idm_mongo_data.tar.gz -C /data/db

RUN rm /data/db/idm_mongo_data.tar.gz

# Make the new dir a VOLUME to persists it 
VOLUME /data/db

CMD ["mongod", "--replSet", "rs0", "--bind_ip_all", "--port", "27017"]
