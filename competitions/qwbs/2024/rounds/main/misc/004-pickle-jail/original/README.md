### pickle_jail

> Break this pickle jail to get the flag! (flag格式为 flag{UUID4})

```Dockerfile

FROM python@sha256:c38ead8bcf521573dad837d7ecfdebbc87792202e89953ba8b2b83a9c5a520b6

RUN pip install -i https://mirrors.tuna.tsinghua.edu.cn/pypi/web/simple Faker

```