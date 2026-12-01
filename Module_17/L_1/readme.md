# Домашнее задание к занятию 4 «Работа с roles»

## Подготовка к выполнению

1. * Необязательно. Познакомьтесь с [LightHouse](https://youtu.be/ymlrNlaHzIY?t=929).
2. Создайте два пустых публичных репозитория в любом своём проекте: vector-role и lighthouse-role.
3. Добавьте публичную часть своего ключа к своему профилю на GitHub.

## Основная часть

Ваша цель — разбить ваш playbook на отдельные roles. 

Задача — сделать roles для ClickHouse, Vector и LightHouse и написать playbook для использования этих ролей. 

Ожидаемый результат — существуют три ваших репозитория: два с roles и один с playbook.

**Что нужно сделать**

1. Создайте в старой версии playbook файл `requirements.yml` и заполните его содержимым:

   ```yaml
   ---
     - src: git@github.com:AlexeySetevoi/ansible-clickhouse.git
       scm: git
       version: "1.13"
       name: clickhouse 
   ```

2. При помощи `ansible-galaxy` скачайте себе эту роль.
3. Создайте новый каталог с ролью при помощи `ansible-galaxy role init vector-role`.
4. На основе tasks из старого playbook заполните новую role. Разнесите переменные между `vars` и `default`. 
5. Перенести нужные шаблоны конфигов в `templates`.
6. Опишите в `README.md` обе роли и их параметры. Пример качественной документации ansible role [по ссылке](https://github.com/cloudalchemy/ansible-prometheus).
7. Повторите шаги 3–6 для LightHouse. Помните, что одна роль должна настраивать один продукт.
8. Выложите все roles в репозитории. Проставьте теги, используя семантическую нумерацию. Добавьте roles в `requirements.yml` в playbook.
9. Переработайте playbook на использование roles. Не забудьте про зависимости LightHouse и возможности совмещения `roles` с `tasks`.
10. Выложите playbook в репозиторий.
11. В ответе дайте ссылки на оба репозитория с roles и одну ссылку на репозиторий с playbook.

---

### Решение:

Настроил ssh ключ, команда для проверки ``` ssh -T git@github.com ```

<img width="944" height="50" alt="image" src="https://github.com/user-attachments/assets/891e8e9a-4dfe-420a-926c-26b32030e0c0" />

1.

<img width="635" height="130" alt="image" src="https://github.com/user-attachments/assets/a419ba98-3cdd-425b-8d38-9aad10701c81" />

2. ``` ansible-galaxy install -r requirements.yml -p roles/ ```

<img width="762" height="117" alt="image" src="https://github.com/user-attachments/assets/dd4b6323-6fa7-47f0-839e-d324afb96ef8" />

3. ``` ansible-galaxy role init vector-role ``` + шаги 4,5,6

<img width="599" height="49" alt="image" src="https://github.com/user-attachments/assets/3cb5d3c8-7fac-4f5d-8ea7-f4b997f94a83" />

7. ``` ansible-galaxy role init lighthouse-role ``` + шаги 4,5,6

<img width="630" height="52" alt="image" src="https://github.com/user-attachments/assets/a34e2de2-b733-47c5-8681-758918d702e4" />


8.
```
git init
git add .
git commit -m "feat: add vector-role"
git branch -M main
git remote add origin git@github.com:IvanChet-4/vector-role.git
git push -u origin main

# Проставляем семантический тег
git tag 1.0.0
git push origin 1.0.0
 ```

<img width="756" height="335" alt="image" src="https://github.com/user-attachments/assets/4b0ce2d7-fcfc-453e-a32a-07f77ce40d50" />

```
git init
git add .
git commit -m "feat: add lighthouse-role"
git branch -M main
git remote add origin git@github.com:IvanChet-4/lighthouse-role.git
git push -u origin main

# Проставляем семантический тег
git tag 1.0.0
git push origin 1.0.0
```

<img width="796" height="332" alt="image" src="https://github.com/user-attachments/assets/39a653df-8df0-4e08-84e7-ec8c67946800" />

Обновление [requirements.yml](https://github.com/IvanChet-4/DevOps_ext/blob/main/Module_17/L_1/requirements.yml)

9, 10  
Ссылка на playbook [site.yml](https://github.com/IvanChet-4/DevOps_ext/blob/main/Module_17/L_1/site.yml)   

11.

Репозиторий с role [lighthouse-role](https://github.com/IvanChet-4/lighthouse-role)  
Репозиторий с role [vector-role](https://github.com/IvanChet-4/vector-role)  
Ссылка на playbook [site.yml](https://github.com/IvanChet-4/DevOps_ext/blob/main/Module_17/L_1/site.yml)  
Репозиторий с [playbook](https://github.com/IvanChet-4/DevOps_ext/tree/main/Module_17/L_1)


``` ansible-playbook -i inventory/prod.yml site.yml -K --check ```
<img width="1140" height="681" alt="image" src="https://github.com/user-attachments/assets/1c18cafb-82ce-4b40-b5d8-8ab14fd9af3e" />
