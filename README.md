# img2ascii

Python-скрипт для конвертации изображений в цветной ASCII-арт.

## Требования

- Windows;
- PowerShell;
- Python 3.10+;
- зависимости из `requirements.txt`.

## Установка

Откройте папку репозитория в PowerShell.

1. Создайте виртуальное окружение:

```powershell
py -m venv venv
```

2. Активируйте виртуальное окружение:

```powershell
.\venv\Scripts\Activate.ps1
```

Если PowerShell блокирует запуск скрипта активации, выполните:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

3. Установите зависимости:

```powershell
py -m pip install -r requirements.txt
```

Можно не создавать виртуальное окружение, но тогда зависимости нужно установить глобально:

```powershell
py -m pip install -r requirements.txt
```

## Поддерживаемые форматы

- `.jfif`/`.jpe`/`.jpg`/`.jpeg`
- `.png`
- `.webp`
- `.avif`/`.avifs`
- `.gif`(конвертируется только первый кадр)

## Использование

1. Положите изображение в папку `input`.
2. Запустите скрипт:

```powershell
py .\main.py
```

3. Выберите изображение и размер ASCII-арта.
4. Готовый цветной арт будет выведен в консоль.

## Известные проблемы и ограничения

- При слишком большой ширине арта строки могут переноситься. Ориентируйтесь на ширину окна консоли.
