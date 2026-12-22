# Домашнее задание к занятию 11 «Teamcity»

## Подготовка к выполнению

1. В Yandex Cloud создайте новый инстанс (4CPU4RAM) на основе образа `jetbrains/teamcity-server`.

<img width="605" height="489" alt="image" src="https://github.com/user-attachments/assets/bd144337-52d3-4ef6-b6e6-0773579a4303" />

2. Дождитесь запуска teamcity, выполните первоначальную настройку.

<img width="1420" height="763" alt="image" src="https://github.com/user-attachments/assets/d708b335-5dd7-4946-9052-51a6a068fdcb" />

3. Создайте ещё один инстанс (2CPU4RAM) на основе образа `jetbrains/teamcity-agent`. Пропишите к нему переменную окружения `SERVER_URL: "http://<teamcity_url>:8111"`.

<img width="906" height="414" alt="image" src="https://github.com/user-attachments/assets/db08e64c-9551-4ff8-9b93-a3c73a9f4c87" />

4. Авторизуйте агент.

5. Сделайте fork [репозитория](https://github.com/aragastmatb/example-teamcity).

[Форк example-teamcity](https://github.com/IvanChet-4/example-teamcity)

6. Создайте VM (2CPU4RAM) и запустите [playbook](./infrastructure).

<img width="1198" height="844" alt="image" src="https://github.com/user-attachments/assets/447044ad-451f-48f5-b2f1-3aaebbffd046" />


## Основная часть

1. Создайте новый проект в teamcity на основе fork.

<img width="1098" height="864" alt="image" src="https://github.com/user-attachments/assets/81f7a76e-022f-46fa-9b89-f9c2b3d10291" />

2. Сделайте autodetect конфигурации.

<img width="1802" height="687" alt="image" src="https://github.com/user-attachments/assets/578cdf6e-0d6d-4788-bf53-f9c467e27813" />

<img width="870" height="531" alt="image" src="https://github.com/user-attachments/assets/3d2fce7a-3e5b-42f0-88a9-f8d787e72ae5" />

<img width="1258" height="501" alt="image" src="https://github.com/user-attachments/assets/98b5ff16-9479-4d99-8b81-2cbb9a797b04" />


3. Сохраните необходимые шаги, запустите первую сборку master.

<img width="1794" height="582" alt="image" src="https://github.com/user-attachments/assets/555af998-01ef-4fcc-8717-4769e75d8805" />

4. Поменяйте условия сборки: если сборка по ветке `master`, то должен происходит `mvn clean deploy`, иначе `mvn clean test`.

<img width="1054" height="701" alt="image" src="https://github.com/user-attachments/assets/002096a2-0573-4e8e-8e86-b45b75e5146d" />

5. Для deploy будет необходимо загрузить [settings.xml](./teamcity/settings.xml) в набор конфигураций maven у teamcity, предварительно записав туда креды для подключения к nexus.

<img width="1333" height="536" alt="image" src="https://github.com/user-attachments/assets/b0602aad-7005-43dd-8c7a-11afc76eb5d6" />

6. В pom.xml необходимо поменять ссылки на репозиторий и nexus.

<img width="1372" height="690" alt="image" src="https://github.com/user-attachments/assets/760af215-83c6-4a2f-8e9d-3609106125a3" />

7. Запустите сборку по master, убедитесь, что всё прошло успешно и артефакт появился в nexus.

<img width="1316" height="258" alt="image" src="https://github.com/user-attachments/assets/114eef67-2e5f-402c-9d5d-25d050ccb6d9" />

8. Мигрируйте `build configuration` в репозиторий.

<img width="1013" height="856" alt="image" src="https://github.com/user-attachments/assets/01472850-72d1-4969-a0f3-bbea209fe8ef" />

9. Создайте отдельную ветку `feature/add_reply` в репозитории.

[feature/add_reply](https://github.com/IvanChet-4/example-teamcity/blob/feature/add_reply/.gitignore)

10. Напишите новый метод для класса Welcomer: метод должен возвращать произвольную реплику, содержащую слово `hunter`.

[Welcomer.java](https://github.com/IvanChet-4/example-teamcity/blob/feature/add_reply/src/main/java/plaindoll/Welcomer.java)

11. Дополните тест для нового метода на поиск слова `hunter` в новой реплике.

[WelcomerTest.java](https://github.com/IvanChet-4/example-teamcity/blob/feature/add_reply/src/test/java/plaindoll/WelcomerTest.java)

12. Сделайте push всех изменений в новую ветку репозитория.

[feature/add_reply](https://github.com/IvanChet-4/example-teamcity/tree/feature/add_reply/src)

13. Убедитесь, что сборка самостоятельно запустилась, тесты прошли успешно.

<img width="1325" height="224" alt="image" src="https://github.com/user-attachments/assets/b68b25ea-572e-44c2-bd24-3cf262daaee6" />

14. Внесите изменения из произвольной ветки `feature/add_reply` в `master` через `Merge`.

<img width="1023" height="220" alt="image" src="https://github.com/user-attachments/assets/e56ed0c0-73ef-4bc8-8d11-90f61f66ee4e" />

15. Убедитесь, что нет собранного артефакта в сборке по ветке `master`.

<img width="901" height="235" alt="image" src="https://github.com/user-attachments/assets/21628466-3ec9-4058-9fcb-ad82f5b17d93" />

16. Настройте конфигурацию так, чтобы она собирала `.jar` в артефакты сборки.

<img width="1159" height="111" alt="image" src="https://github.com/user-attachments/assets/c04a54ad-3020-4d13-bab5-1ff9ce687dce" />

17. Проведите повторную сборку мастера, убедитесь, что сбора прошла успешно и артефакты собраны.
18. Проверьте, что конфигурация в репозитории содержит все настройки конфигурации из teamcity.
19. В ответе пришлите ссылку на репозиторий.

---

### Как оформить решение задания

Выполненное домашнее задание пришлите в виде ссылки на .md-файл в вашем репозитории.

---
