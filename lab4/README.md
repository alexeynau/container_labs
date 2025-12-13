# Лабораторная 4. Разворачиваем свое приложение в k8s

## Запуск
```sh
# 1. Собрать кастомный образ
docker build -t lr4-app:1.0 -f ./app/Dockerfile ./app

# 2. Создать namespace
kubectl apply -f k8s/00-namespace.yaml

# 3. Создать secret (пароль БД)
kubectl -n lr4 create secret generic app-secret \
  --from-literal=POSTGRES_PASSWORD='mysecretpassword'

# 4. Применить все остальные манифесты
kubectl apply -f k8s/
```
## 0. Перед началом

0.1. Проверяем доступность k8s

![alt text](img/image.png)

0.2 Проверяем доступность кластера

![alt text](img/image2.png)

0.3 Подготовим репозиторий

Возьмем приложение из второй лабораторной работы, создадим директорию под k8s манифесты

![alt text](img/image3.png)

## 1. Создаем Namespace

Применяем манифест с namespace

![alt text](img/image4.png)

## 2. Настраиваем ConfigMap и Secret

2.1 Создаем ConfigMap

По сути просто переносим переменные из `.env`

![alt text](img/image5.png)

2.2 Создаем Secret для пароля:

```sh
kubectl -n lr4 create secret generic app-secret \
  --from-literal=POSTGRES_PASSWORD='mysecretpassword'
```

Не создаем yaml потому что в реальных репозиториях Secret обычно не коммитят в открытом виде.

![alt text](img/image6.png)

## 3. Создаем Volume для Postgres

![alt text](img/image9.png)

## 4. Создаем Deployment для Postgres

Создаем Deployment и ждем запуска контейнера

![alt text](img/image8.png)

## 5. Создаем Service для Postgres

![alt text](img/image7.png)

Service используется для предоставления стабильной точки доступа к подам с базой данных. Он обеспечивает постоянное DNS имя и ip адрес, независимо от жизни подов, и направляет трафик на поды по значению selector.

## 6. Собираем образ

```sh
docker build -t lr4-app:1.0 -f ./app/Dockerfile ./app
```

## 7. Создаем Deployment для приложения

Миграции накатываются с помощью initContainers и того же образа.

![alt text](img/image10.png)

## 8. Создаем Service для приложения

Получив NodePort проверяем доступность сервиса по его двум endpoint

![alt text](img/image11.png)

## 9. Добавляем Readiness и Livness пробы
Обновляем `./k8s/20-app-deployment.yaml` и добавляем туда пробы на endpoint /ping. 

Применяем обновленный манифест, а затем смотрим состояние этих проб

![alt text](img/image12.png)

## 10. Результат
![alt text](img/image13.png)