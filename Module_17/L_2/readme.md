# Домашнее задание к занятию 6 «Создание собственных модулей»

## Подготовка к выполнению

1. Создайте пустой публичный репозиторий в своём любом проекте: `my_own_collection`.

<img width="531" height="293" alt="image" src="https://github.com/user-attachments/assets/8f468e56-e3b0-4372-a0ed-f2851f802401" />

2. Скачайте репозиторий Ansible: `git clone https://github.com/ansible/ansible.git` по любому, удобному вам пути.  

<img width="837" height="178" alt="image" src="https://github.com/user-attachments/assets/f6b53f87-517f-4968-9bb0-da15ce51fbb2" />

3. Зайдите в директорию Ansible: `cd ansible`.

<img width="431" height="59" alt="image" src="https://github.com/user-attachments/assets/5beb24c5-5d07-4206-be17-e3ea5848ccfc" />

4. Создайте виртуальное окружение: `python3 -m venv venv`.

<img width="553" height="48" alt="image" src="https://github.com/user-attachments/assets/dd90bce4-4459-4110-bbfc-b544ec18a0c4" />

5. Активируйте виртуальное окружение: `. venv/bin/activate`. Дальнейшие действия производятся только в виртуальном окружении.

<img width="528" height="52" alt="image" src="https://github.com/user-attachments/assets/225756d5-d1bf-4375-8231-b753124d6f09" />

6. Установите зависимости `pip install -r requirements.txt`.

<img width="1463" height="739" alt="image" src="https://github.com/user-attachments/assets/8de93a09-daf4-4b10-892e-5c2b3b76b020" />

7. Запустите настройку окружения `. hacking/env-setup`.

<img width="1858" height="277" alt="image" src="https://github.com/user-attachments/assets/8b392411-5697-4026-a182-728975153401" />

8. Если все шаги прошли успешно — выйдите из виртуального окружения `deactivate`.

<img width="535" height="53" alt="image" src="https://github.com/user-attachments/assets/183dd392-3a42-4bcd-94d1-e78c3f4f8771" />

9. Ваше окружение настроено. Чтобы запустить его, нужно находиться в директории `ansible` и выполнить конструкцию `. venv/bin/activate && . hacking/env-setup`.

<img width="1869" height="270" alt="image" src="https://github.com/user-attachments/assets/ad4f186f-249d-42c2-9190-58bb53a290ee" />

## Основная часть

Ваша цель — написать собственный module, который вы можете использовать в своей role через playbook. Всё это должно быть собрано в виде collection и отправлено в ваш репозиторий.

**Шаг 1.** В виртуальном окружении создайте новый `my_own_module.py` файл.

<img width="627" height="45" alt="image" src="https://github.com/user-attachments/assets/ab3d2242-c9f5-467c-a85b-43f758bb29ea" />

**Шаг 2.** Наполните его содержимым:

```python
#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_test

short_description: This is my test module

# If this is part of a collection, you need to use semantic versioning,
# i.e. the version is of the form "2.5.0" and not "2.4".
version_added: "1.0.0"

description: This is my longer description explaining my test module.

options:
    name:
        description: This is the message to send to the test module.
        required: true
        type: str
    new:
        description:
            - Control to demo if the result of this module is changed or not.
            - Parameter description can be a list as well.
        required: false
        type: bool
# Specify this value according to your collection
# in format of namespace.collection.doc_fragment_name
extends_documentation_fragment:
    - my_namespace.my_collection.my_doc_fragment_name

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
# Pass in a message
- name: Test with a message
  my_namespace.my_collection.my_test:
    name: hello world

# pass in a message and have changed true
- name: Test with a message and changed output
  my_namespace.my_collection.my_test:
    name: hello world
    new: true

# fail the module
- name: Test failure of the module
  my_namespace.my_collection.my_test:
    name: fail me
'''

RETURN = r'''
# These are examples of possible return values, and in general should use other names for return values.
original_message:
    description: The original name param that was passed in.
    type: str
    returned: always
    sample: 'hello world'
message:
    description: The output message that the test module generates.
    type: str
    returned: always
    sample: 'goodbye'
'''

from ansible.module_utils.basic import AnsibleModule


def run_module():
    # define available arguments/parameters a user can pass to the module
    module_args = dict(
        name=dict(type='str', required=True),
        new=dict(type='bool', required=False, default=False)
    )

    # seed the result dict in the object
    # we primarily care about changed and state
    # changed is if this module effectively modified the target
    # state will include any data that you want your module to pass back
    # for consumption, for example, in a subsequent task
    result = dict(
        changed=False,
        original_message='',
        message=''
    )

    # the AnsibleModule object will be our abstraction working with Ansible
    # this includes instantiation, a couple of common attr would be the
    # args/params passed to the execution, as well as if the module
    # supports check mode
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    # if the user is working with this module in only check mode we do not
    # want to make any changes to the environment, just return the current
    # state with no modifications
    if module.check_mode:
        module.exit_json(**result)

    # manipulate or modify the state as needed (this is going to be the
    # part where your module will do what it needs to do)
    result['original_message'] = module.params['name']
    result['message'] = 'goodbye'

    # use whatever logic you need to determine whether or not this module
    # made any modifications to your target
    if module.params['new']:
        result['changed'] = True

    # during the execution of the module, if there is an exception or a
    # conditional state that effectively causes a failure, run
    # AnsibleModule.fail_json() to pass in the message and the result
    if module.params['name'] == 'fail me':
        module.fail_json(msg='You requested this to fail', **result)

    # in the event of a successful module execution, you will want to
    # simple AnsibleModule.exit_json(), passing the key/value results
    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
```
Или возьмите это наполнение [из статьи](https://docs.ansible.com/ansible/latest/dev_guide/developing_modules_general.html#creating-a-module).

<img width="627" height="45" alt="image" src="https://github.com/user-attachments/assets/bae63b89-696d-4d76-b564-dd55f83f1ae2" />

**Шаг 3.** Заполните файл в соответствии с требованиями Ansible так, чтобы он выполнял основную задачу: module должен создавать текстовый файл на удалённом хосте по пути, определённом в параметре `path`, с содержимым, определённым в параметре `content`.

```
#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Create a text file with specified content

version_added: "1.0.0"

description: This module creates a text file at the specified path with the given content on a remote host.

options:
    path:
        description: Full path to the file to be created.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str

author:
    - Your Name (@yourGitHubHandle)
'''

EXAMPLES = r'''
- name: Create a file with custom content
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/test_file.txt
    content: "Hello, Ansible!"
'''

RETURN = r'''
path:
    description: Path to the created or modified file.
    type: str
    returned: always
    sample: '/tmp/test_file.txt'
message:
    description: Status message of the operation.
    type: str
    returned: always
    sample: 'File successfully created or updated'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    # 1. Описываем параметры, которые принимает модуль
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    # 2. Структура ответа модуля
    result = dict(
        changed=False,
        path='',
        message=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    file_path = module.params['path']
    file_content = module.params['content']
    result['path'] = file_path

    # 3. Проверка на идемпотентность: существует ли файл и такой ли в нём текст
    file_exists = os.path.exists(file_path)
    content_matches = False

    if file_exists:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                if f.read() == file_content:
                    content_matches = True
        except Exception as e:
            module.fail_json(msg=f"Failed to read existing file: {str(e)}", **result)

    # Если файл уже существует и содержимое совпадает — выходим без изменений
    if file_exists and content_matches:
        result['message'] = 'File already exists with the exact content'
        module.exit_json(**result)

    # 4. Если файла нет или текст другой — фиксируем изменение
    result['changed'] = True

    # Если запущен режим проверки (--check), файл на диск не пишем
    if module.check_mode:
        result['message'] = 'File would be created or updated (check mode)'
        module.exit_json(**result)

    # 5. Создаём директории (если нужно) и записываем файл
    try:
        dir_name = os.path.dirname(file_path)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name, exist_ok=True)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(file_content)

        result['message'] = 'File successfully created or updated'
    except Exception as e:
        module.fail_json(msg=f"Failed to write file: {str(e)}", **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
```

**Шаг 4.** Проверьте module на исполняемость локально.

<img width="1868" height="145" alt="image" src="https://github.com/user-attachments/assets/94380f73-137d-4464-a7e3-f26861a7e90b" />

**Шаг 5.** Напишите single task playbook и используйте module в нём.

**Шаг 6.** Проверьте через playbook на идемпотентность.

**Шаг 7.** Выйдите из виртуального окружения.

**Шаг 8.** Инициализируйте новую collection: `ansible-galaxy collection init my_own_namespace.yandex_cloud_elk`.

**Шаг 9.** В эту collection перенесите свой module в соответствующую директорию.

**Шаг 10.** Single task playbook преобразуйте в single task role и перенесите в collection. У role должны быть default всех параметров module.

**Шаг 11.** Создайте playbook для использования этой role.

**Шаг 12.** Заполните всю документацию по collection, выложите в свой репозиторий, поставьте тег `1.0.0` на этот коммит.

**Шаг 13.** Создайте .tar.gz этой collection: `ansible-galaxy collection build` в корневой директории collection.

**Шаг 14.** Создайте ещё одну директорию любого наименования, перенесите туда single task playbook и архив c collection.

**Шаг 15.** Установите collection из локального архива: `ansible-galaxy collection install <archivename>.tar.gz`.

**Шаг 16.** Запустите playbook, убедитесь, что он работает.

**Шаг 17.** В ответ необходимо прислать ссылки на collection и tar.gz архив, а также скриншоты выполнения пунктов 4, 6, 15 и 16.

## Необязательная часть

1. Реализуйте свой модуль для создания хостов в Yandex Cloud.
2. Модуль может и должен иметь зависимость от `yc`, основной функционал: создание ВМ с нужным сайзингом на основе нужной ОС. Дополнительные модули по созданию кластеров ClickHouse, MySQL и прочего реализовывать не надо, достаточно простейшего создания ВМ.
3. Модуль может формировать динамическое inventory, но эта часть не является обязательной, достаточно, чтобы он делал хосты с указанной спецификацией в YAML.
4. Протестируйте модуль на идемпотентность, исполнимость. При успехе добавьте этот модуль в свою коллекцию.
5. Измените playbook так, чтобы он умел создавать инфраструктуру под inventory, а после устанавливал весь ваш стек Observability на нужные хосты и настраивал его.
6. В итоге ваша коллекция обязательно должна содержать: clickhouse-role (если есть своя), lighthouse-role, vector-role, два модуля: my_own_module и модуль управления Yandex Cloud хостами и playbook, который демонстрирует создание Observability стека.

---

### Как оформить решение задания

Выполненное домашнее задание пришлите в виде ссылки на .md-файл в вашем репозитории.

---
