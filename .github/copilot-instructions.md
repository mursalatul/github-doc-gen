## Краткое руководство для AI-кодёров (github-doc-gen)
## .github/copilot-instructions.md — кратко и по делу

Цель: помочь AI-агенту быстро и безопасно править этот репозиторий. Проект — простая утилита на Python, которая собирает список файлов/папок в корне и перезаписывает `DOCUMENTATION.md`.

Что важно знать (быстро)
- Основной скрипт: `UPDATE_DOC.py` — вызывает `Files.get_all_valid_folder_files_dict()` и `CreateDocumentation.writedoc()`.
- Конфиг: `UPDATE_DOC_DATA.py` — изменяйте `content` и `git_info['root_branch']` здесь. Пример:

  ```py
  git_info = { 'root_branch': 'master' }
  ```

- Workflow: `.github/workflows/run_update_doc_script.yml` — `UPDATE_DOC.py` читает и перезаписывает 6-ю строку (index 5) с именем ветки. Не меняйте workflow вручную без проверки.

Ключевые проверки перед правкой
1) Убедиться, что `.github/workflows/run_update_doc_script.yml` существует — иначе `UPDATE_DOC.py` выбросит FileNotFoundError.
2) При изменении ветки — правьте `git_info['root_branch']` в `UPDATE_DOC_DATA.py`, а не вручную строку в YAML.

Команды, которые понадобятся
- Локально запустить генерацию: `python3 UPDATE_DOC.py` (перезапишет `DOCUMENTATION.md`).
- Проверить изменения: `git status` / `git diff`.
- (Опционально) Docker: `docker build -t githubdocgen .` и `docker run --rm githubdocgen` — контейнер показывает `fortune`, он демонстрационный.

Примеры конкретных мест для правок
- Добавить/исключить файлы: редактируйте `content['ignore']` в `UPDATE_DOC_DATA.py`.
- Формат ссылок: `CreateDocumentation.manage_space()` заменяет пробелы на `%20` — используйте готовую функцию при работе с путями.

Нюансы и меры предосторожности
- Скрипт изменяет workflow по фиксированной строке — безопаснее править `git_info` и запускать скрипт.
- README содержит опечатку `UPDATE_DOC_DATE.py` — не принимать это за настоящий файл; используйте `UPDATE_DOC_DATA.py`.

Если нужно — могу:
- запустить `python3 UPDATE_DOC.py` и показать diff (создам ветку/PR при желании);
- добавить защиту в `UPDATE_DOC.py` (проверка существования workflow и более безопасная замена ветки).

Оставьте фидбек: добавлю примеры/тесты или сокращу ещё сильнее.
