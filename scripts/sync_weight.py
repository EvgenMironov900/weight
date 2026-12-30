#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 28.12.2026 — синхронизация weight.json с Яндекс.Диском (rclone)

import os
import shutil
import subprocess
import sys

# === КОНСТАНТЫ ===
ПУТЬ_ПРОЕКТА = os.path.dirname(os.path.abspath(__file__))
ФАЙЛ_ДАННЫХ = os.path.join(ПУТЬ_ПРОЕКТА, '..', 'weight.json')

УДАЛЁННЫЙ_КАТАЛОГ = 'yadisk:Облачные_папки/EE/Projects/weight'
УДАЛЁННЫЙ_JSON = УДАЛЁННЫЙ_КАТАЛОГ + '/weight.json'

def программа_rclone():
    """Путь к rclone. Для отладки можно переопределить переменной WEIGHT_RCLONE."""
    из_окружения = os.environ.get('WEIGHT_RCLONE')
    if из_окружения is not None:
        return из_окружения if os.path.isfile(из_окружения) else None
    return shutil.which('rclone')


def выполнить_rclone(аргументы):
    """Запускает rclone, возвращает (успех, stdout)."""
    программа = программа_rclone()
    if not программа:
        return False, ''
    print("⏳ Обращение к Яндекс Диску, это займёт несколько секунд...")
    результат = subprocess.run([программа] + аргументы,
                               capture_output=True, text=True)
    return результат.returncode == 0, результат.stdout


def синхронизировать():
    """Отправляет weight.json на Яндекс.Диск."""
    if not os.path.exists(ФАЙЛ_ДАННЫХ):
        print(f"❌ Файл {ФАЙЛ_ДАННЫХ} не найден.")
        sys.exit(1)

    if not программа_rclone():
        print("❌ rclone не найден. Установите его (sudo apt install rclone) "
              "и настройте через 'rclone config' (remote с именем yadisk).")
        sys.exit(1)

    if выполнить_rclone(['copyto', ФАЙЛ_ДАННЫХ, УДАЛЁННЫЙ_JSON])[0]:
        print("✅ weight.json отправлен на Диск.")
    else:
        print("❌ Не удалось отправить weight.json на Диск.")


if __name__ == '__main__':
    синхронизировать()
