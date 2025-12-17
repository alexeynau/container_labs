# Лабораторная 3

## Вопрос 1
Важен ли порядок выполнения этих манифестов? Почему?
- Deployment жёстко зависит от ConfigMap. Поэтому ConfigMap должен запускать строго до Deployment

## Вопрос 2
что (и почему) произойдет, если отскейлить 
количество реплик postgres-deployment в 0, затем обратно в 1, 
после чего попробовать снова зайти на Nextcloud?
- Nextcloud «сбросится» как новый, поскольку удалится БД, потом снова восстановится.

## 10. Результат
![alt text](img/minikube.jpg)
![alt text](img/nextcloud_installed.jpg)
![alt text](img/kubectl_get.jpg)
![alt text](img/new_manifests.jpg)