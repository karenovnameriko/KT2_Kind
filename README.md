# KT2 — Развёртывание многокомпонентного приложения в kind

## Исходное задание

КТ2. Контрольная точка. Финальное задание объединяет все три блока. Развернуть в kind-кластере многокомпонентное приложение:

- Frontend (можно nginx из Terraform как отправную точку) — Deployment + Service;
- Backend — свой собранный образ (Python/Node/что угодно), Deployment + Service;
- ConfigMap — конфигурация backend (например адрес или текстовое сообщение);
- Secret — хотя бы одно чувствительное значение (условное, для тренировки механики kubectl createsecret);
- Ingress — единая точка входа снаружи, маршрутизация `/` → frontend, `/api` → backend.

Сдаётся:
1. Все YAML-манифесты (в репозитории);
2. Скриншот/вывод `kubectl get all` в работающем состоянии;
3. Скриншот/вывод успешного запроса через Ingress к обоим сервисам;
4. Скриншоты в README вместе с заданием.

Опционально: Helm-чарт вместо манифестов.

## Выполнение

Создан кластер Kubernetes `kt2` с помощью kind. Для приложения подготовлены два Docker-образа:

- Frontend — Nginx, отображает HTML-страницу.
- Backend — Python Flask, возвращает JSON-ответ.

Для Backend созданы ConfigMap и Secret. Их значения передаются в контейнер через переменные окружения.

Созданы Deployment и Service для обоих компонентов. Для внешнего доступа установлен Ingress Controller Nginx и настроен Ingress:

- `/` направляет запросы к Frontend;
- `/api` направляет запросы к Backend.

## Проверка работы

Команда `kubectl get all` показывает созданные ресурсы Kubernetes. Оба Pod находятся в состоянии `Running`.

Команда `kubectl get ingress` показывает настроенный Ingress.

Запрос `curl http://localhost/` возвращает HTML-страницу Frontend.

Запрос `curl http://localhost/api` возвращает JSON с сообщением из ConfigMap и признаком наличия Secret.

## Результат

Многокомпонентное приложение успешно развёрнуто в kind-кластере. Доступ к Frontend и Backend осуществляется через единый Ingress.

### Состояние ресурсов

![Состояние ресурсов Kubernetes](screenshots/status.png)

### Проверка запросов через Ingress

![Проверка Frontend и Backend](screenshots/check.png)