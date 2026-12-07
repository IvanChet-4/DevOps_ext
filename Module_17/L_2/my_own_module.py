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
