# Эмулятор оболочки — Вариант 7, Этап 5

## Что сделано

- Этапы 1–4 (GUI, конфиг, VFS, ls/cd/wc/find)
- Команды **mkdir** и **rm** (изменения только в памяти)
- Стартовый скрипт `scripts/test_stage5.sh`

## Запуск

```sh
python3 src/emulator.py --config configs/config.toml
```

Эмулятор выполнит демонстрационный скрипт и оставит окно открытым.
Введите `exit` в окне эмулятора, чтобы завершить работу.

```sh
python3 tests/test_vfs.py
python3 -m unittest discover -s tests -p test_startup.py
```

## Команды

| Команда | Описание |
|---------|----------|
| ls [path] | список файлов |
| cd [path] | смена директории |
| pwd | текущий путь |
| wc file | строки, слова, байты |
| find [path] -name name | поиск |
| mkdir path | создать директорию |
| rm path | удалить файл/пустую папку |
| exit | выход |

## Примеры

```
$ mkdir /tmp
создано: /tmp
$ ls /
d  bin
d  etc
d  home
d  tmp
$ rm /tmp
удалено: /tmp
```
