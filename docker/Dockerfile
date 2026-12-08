FROM eclipse-temurin:11-jre
ARG V=2.5.16
RUN apt-get update && apt-get install -y --no-install-recommends wget \
 && wget -q https://dlcdn.apache.org/hbase/$V/hbase-$V-bin.tar.gz \
 && tar xzf hbase-$V-bin.tar.gz -C /opt && rm hbase-$V-bin.tar.gz \
 && ln -s /opt/hbase-$V /opt/hbase
ENV HBASE_HOME=/opt/hbase PATH=$PATH:/opt/hbase/bin
COPY hbase-site.xml /opt/hbase/conf/hbase-site.xml
EXPOSE 16010
CMD ["bash", "-c", "start-hbase.sh && tail -F /opt/hbase/logs/*.log"]
