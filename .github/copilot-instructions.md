## Краткое руководство для AI-кодёров (github-doc-gen)

Ниже — компактный набор инструкций, которые помогут агенту быстро начать работу с этим репозиторием и вносить безопасные изменения.

- Проект: небольшой Python-инструмент, который генерирует/обновляет `DOCUMENTATION.md` по содержимому корня репозитория.
- Входы: файлы в корне репозитория; конфиг — `UPDATE_DOC_DATA.py`.
- Выход: обновлённый `DOCUMENTATION.md`. Скрипт также правит `.github/workflows/run_update_doc_script.yml` (строка с именем ветки).

Ключевые файлы (опорные точки)
- `UPDATE_DOC.py` — основная логика: собирает список файлов/папок и пишет `DOCUMENTATION.md`. См. функции `Files.get_all_valid_folder_files_dict` и `CreateDocumentation.writedoc`.
- `UPDATE_DOC_DATA.py` — конфигурация (`content`, `git_info`). Обратите внимание: `git_info['root_branch']` по умолчанию `master`.
- `.github/workflows/run_update_doc_script.yml` — Github Action, пример в `README.md`. `UPDATE_DOC.py` читает/перезаписывает шестую строку (индекс 5) для ветки — осторожно с индексными правками.
- `DOCUMENTATION.md` — результат; формат: заголовок + список ссылок на `tree/<branch>/<path>` (используется `manage_space` для кодирования пробелов в `%20`).
- `compose.yaml`, `compose.debug.yaml`, `Dockerfile` — примеры контейнеризации. Dockerfile в репозитории выдаёт `fortune` (не запускает Python-инструменты).
- `test/test.py` — заглушка (пустой файл). Тестов нет; выполняется как `python3 test/test.py` при необходимости.

Быстрые команды (примерные)
- Запустить локально генерацию документации:
  - python3 UPDATE_DOC.py
  - (результат) — `DOCUMENTATION.md` обновится; файл workflow может быть изменён под `git_info['root_branch']`.
- Docker:
  - Собрать: `docker build -t githubdocgen .`
  - Запустить: `docker run --rm githubdocgen`
  - Через compose: `docker compose -f compose.yaml up --build` (debug: `compose.debug.yaml`).

Проектные особенности и нюансы (важно для агента)
- Скрипт жёстко читает/меняет `.github/workflows/run_update_doc_script.yml` по конкретному индексу строки — изменять workflow вручную нужно аккуратно, иначе `UPDATE_DOC.py` может переписать содержимое.
- Конфигурация игнорирования файлов находится в `UPDATE_DOC_DATA.py` (`content['ignore']`). Изменяйте её там, а не правьте `UPDATE_DOC.py`.
- README содержит опечатки/несоответствия (например, `UPDATE_DOC_DATE.py` в тексте вместо `UPDATE_DOC_DATA.py`). Учитывайте реальные имена файлов в проекте при внесении правок.
- Dockerfile не запускает скрипты генерации; контейнер и инструкция в compose служат как пример образа, но не заменяют `python3 UPDATE_DOC.py`.

Контракт изменений
- Вход: изменения в `UPDATE_DOC_DATA.py` (настройки), новые файлы в корне репо.
- Побочный эффект: `DOCUMENTATION.md` перезаписывается и `.github/workflows/run_update_doc_script.yml` может быть обновлён для ветки.
- Ошибки: отсутствие `.github/workflows/run_update_doc_script.yml` приведёт к FileNotFoundError в `UPDATE_DOC.py` — проверяйте наличие файла перед изменениями.

Безопасные практики для агента
- Перед коммитом: запускайте `python3 UPDATE_DOC.py` локально и проверяйте diff (`git diff`) — скрипт автоматически форматирует `DOCUMENTATION.md`.
- Не изменяйте workflow методом по строкам — если нужно обновить ветку, меняйте `git_info['root_branch']` в `UPDATE_DOC_DATA.py` и прогоняйте `UPDATE_DOC.py`.
- Если добавляете новые автоматические правки, покрывайте их небольшими unit- тестами или явной проверкой существования `.github/workflows`.

Если что-то неясно или нужен более подробный шаг (например, рекомендации по созданию теста для генератора), напишите — обновлю инструкцию.
