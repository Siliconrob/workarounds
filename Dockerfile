#LABEL version="1.0" maintainer="Silicon Rob"
FROM public.ecr.aws/lambda/python:3.14

ARG OPENSSL_VERSION=3.6.2
ARG OPENSSL_FIPS_VERSION=3.1.2

#COPY pyproject.toml ${LAMBDA_TASK_ROOT}
#COPY uv.lock ${LAMBDA_TASK_ROOT}
#ADD requirements.txt ${LAMBDA_TASK_ROOT}

RUN dnf update -y && \
    dnf install -y wget && \
    dnf install -y which && \
    dnf install -y perl && \
    dnf install -y tar && \
    dnf clean all


RUN wget https://www.openssl.org/source/openssl-$OPENSSL_FIPS_VERSION.tar.gz && \
    tar -xf openssl-$OPENSSL_FIPS_VERSION.tar.gz && \
    cd openssl-$OPENSSL_FIPS_VERSION && \
    ./Configure enable-fips && \
    make -j $(nproc) -s && \
    make -j $(nproc) -s install && \
    openssl fipsinstall -out /usr/local/ssl/fipsmodule.cnf -module /usr/local/lib64/ossl-modules/fips.so && \
    cd ..

RUN wget https://www.openssl.org/source/openssl-$OPENSSL_VERSION.tar.gz && \
    tar -xf openssl-$OPENSSL_VERSION.tar.gz && \
    cd openssl-$OPENSSL_VERSION && \
    ./Configure enable-fips && \
    make -j $(nproc) -s && \
    cd ..

RUN cp openssl-$OPENSSL_FIPS_VERSION/providers/fips.so openssl-$OPENSSL_VERSION/providers/. && \
    cp openssl-$OPENSSL_FIPS_VERSION/providers/fipsmodule.cnf openssl-$OPENSSL_VERSION/providers/. && \
    cd openssl-$OPENSSL_FIPS_VERSION && \
    make -j $(nproc) -s install_fips && \
    cd ../openssl-$OPENSSL_VERSION && \
    ./util/wrap.pl -fips openssl fipsinstall -out /usr/local/ssl/fipsmodule.cnf -module /usr/local/lib64/ossl-modules/fips.so


#    cd openssl-3.6.2 && \
#    ./util/wrap.pl -fips apps/openssl list -provider-path providers -provider fips -providers
#


#RUN cp ../openssl-3.1.2/providers/fips.so providers/. && \
#    cp ../openssl-3.1.2/providers/fipsmodule.cnf providers/. && \
#    ./util/wrap.pl -fips apps/openssl list -provider-path providers -provider fips -providers && \
#    make tests


#    dnf install -y openssl && \
#    dnf install -y g++ && \
#    dnf clean all && \

# Set the CMD to your handler (could also be done as a parameter override outside of the Dockerfile)
CMD [ "main.handler" ]
