#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
clean_cline_20d.py  (задача: чистка истории сессий Cline, окно 20 дней)

Назначение:
 1. Проверить, что Cline / VS Code не держат блокировку sessions.db
    (открытые процессы -> предупреждение и выход БЕЗ изменений).
 2. Сделать страховочную копию sessions.db (+ -wal, -shm) и globalState.json
    в D:\\AI\\log\\urn\\cline\\cline_state_backup\\.
 3. Удалить папки сессий старше 20 дней и соответствующие строки
    из таблицы sessions (sessions.db), затем выполнить VACUUM.
 4. Вывести точный отчёт.

По умолчанию -- ПРЕДПРОСМОТР (ничего не меняется).
Для реальной очистки запускать с флагом --apply.

Примеры:
    python clean_cline_20d.py            (предпросмотр)
    python clean_cline_20d.py --apply    (выполнить очистку)
"""

import os
import sys
import csv
import shutil
import sqlite3
import datetime
import subprocess

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HOME = os.environ["USERPROFILE"]
DATA = os.path.join(HOME, ".cline", "data")
SESS = os.path.join(DATA, "sessions")
DB = os.path.join(DATA, "db", "sessions.db")
DB_WAL = DB + "-wal"
DB_SHM = DB + "-shm"
GS = os.path.join(DATA, "globalState.json")
BACKUP = r"D:\AI\log\urn\cline\cline_state_backup"
REPORT = r"D:\AI\log\urn\cline\clean_cline_20d_report.txt"
DAYS = 20

BLOCK_PROCS = {
    "code.exe", "code - insiders.exe", "code-insiders.exe",
    "cline.exe", "cursor.exe", "windsurf.exe", "vscodium.exe",
}

_lines = []


def log(msg=""):
    print(msg)
    _lines.append(str(msg))


def check_processes():
    """Возвращает список найденных процессов-держателей."""
    found = []
    try:
        out = subprocess.run(
            ["tasklist", "/FO", "CSV", "/NH"],
            capture_output=True, text=True, timeout=20,
         creationflags=0x08000000).stdout
    except Exception as e:
        log("[!] Не удалось получить список процессов: %s" % e)
        return found
    for row in csv.reader(out.splitlines()):
        if not row:
            continue
        name = row[0].strip().lower()
        if name in BLOCK_PROCS:
            found.append(row[0].strip())
    return sorted(set(found))


def check_db_lock():
    """Пробует взять эксклюзивную блокировку БД. True = свободна."""
    try:
        con = sqlite3.connect(DB, timeout=2)
        try:
            con.execute("BEGIN EXCLUSIVE")
            con.rollback()
            return True
        except sqlite3.OperationalError as e:
            log("[!] sessions.db заблокирована: %s" % e)
            return False
        finally:
            con.close()
    except Exception as e:
        log("[!] Не удалось открыть sessions.db: %s" % e)
        return False


def dirsize(path):
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            try:
                total += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    return total


def collect_old_folders(cut):
    old, new = [], []
    for d in os.listdir(SESS):
        p = os.path.join(SESS, d)
        if not os.path.isdir(p):
            continue
        mt = datetime.datetime.fromtimestamp(
            os.path.getmtime(p), datetime.timezone.utc)
        (old if mt < cut else new).append(d)
    return old, new


def row_folder_name(messages_path):
    if not messages_path:
        return None
    return os.path.basename(os.path.dirname(messages_path))


def main():
    apply_run = "--apply" in sys.argv
    now = datetime.datetime.now(datetime.timezone.utc)
    cut = now - datetime.timedelta(days=DAYS)

    log("=== clean_cline_20d.py ===")
    log("Режим: %s" % ("ПРИМЕНЕНИЕ (--apply)" if apply_run else "ПРЕДПРОСМОТР (изменения не вносятся)"))
    log("Порог (UTC): %s" % cut.strftime("%Y-%m-%d %H:%M"))
    log("Папка сессий: %s" % SESS)
    log("Индекс:       %s" % DB)
    log("")

    if not os.path.isdir(SESS):
        log("[СТОП] Папка сессий не найдена: %s" % SESS)
        return 2
    if not os.path.isfile(DB):
        log("[СТОП] Индекс не найден: %s" % DB)
        return 2

    old, new = collect_old_folders(cut)
    old_set = set(old)
    size_old = sum(dirsize(os.path.join(SESS, d)) for d in old)

    con = sqlite3.connect(DB, timeout=10)
    cur = con.cursor()
    try:
        rows = cur.execute(
            "SELECT session_id, messages_path FROM sessions").fetchall()
    except sqlite3.OperationalError as e:
        log("[СТОП] Таблица sessions недоступна: %s" % e)
        con.close()
        return 2

    rows_to_del = []
    for sid, mpath in rows:
        fname = row_folder_name(mpath)
        if fname in old_set:
            rows_to_del.append(sid)

    log("Папок всего:        %d" % (len(old) + len(new)))
    log("Папок старше %d дн: %d (%.2f MB / %.3f GB) -- к удалению" % (
        DAYS, len(old), size_old / 1048576, size_old / 1073741824))
    log("Папок в окне:       %d" % len(new))
    log("Строк в sessions:   %d" % len(rows))
    log("Строк к удалению:   %d" % len(rows_to_del))
    log("")

    if not old:
        log("Нет папок старше %d дней -- нечего удалять." % DAYS)
        con.close()
        return 0

    if not apply_run:
        log("ПРЕДПРОСМОТР завершён. Для очистки запустите с флагом --apply.")
        log("Пример первых кандидатов: %s" % ", ".join(old[:5]))
        con.close()
        return 0

    # --- 1. Проверка блокировок (перед любыми изменениями) ---
    procs = check_processes()
    if procs:
        log("[СТОП] Обнаружены процессы, которые могут держать блокировку:")
        for p in procs:
            log("       - %s" % p)
        log("Закрой Cline / VS Code и запусти скрипт заново. Изменений НЕ внесено.")
        con.close()
        return 3
    if not check_db_lock():
        log("[СТОП] sessions.db не удалось заблокировать эксклюзивно. Изменений НЕ внесено.")
        con.close()
        return 3

    con.close()

    # --- 2. Страховочная копия ---
    os.makedirs(BACKUP, exist_ok=True)
    stamp = now.strftime("%Y%m%d_%H%M%S")
    for src in (DB, DB_WAL, DB_SHM, GS):
        if os.path.isfile(src):
            dst = os.path.join(BACKUP, "%s.%s" % (os.path.basename(src), stamp))
            shutil.copy2(src, dst)
            log("[бэкап] %s -> %s" % (os.path.basename(src), dst))
    log("")

    # --- 3. Удаление папок ---
    removed_folders = 0
    errors = []
    for d in old:
        p = os.path.join(SESS, d)
        try:
            shutil.rmtree(p)
            removed_folders += 1
        except Exception as e:
            errors.append("%s: %s" % (d, e))
    log("Удалено папок: %d" % removed_folders)

    # --- 4. Удаление строк из sessions.db + VACUUM ---
    con = sqlite3.connect(DB, timeout=30)
    cur = con.cursor()
    cur.execute("BEGIN")
    deleted_rows = 0
    for sid in rows_to_del:
        cur.execute("DELETE FROM sessions WHERE session_id = ?", (sid,))
        deleted_rows += cur.rowcount
    con.commit()
    log("Удалено строк: %d" % deleted_rows)
    cur.execute("VACUUM")
    con.commit()
    remain_rows = cur.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]
    con.close()

    remain_folders = sum(1 for d in os.listdir(SESS) if os.path.isdir(os.path.join(SESS, d)))

    log("")
    log("=== ИТОГ ===")
    log("Удалено папок:   %d" % removed_folders)
    log("Удалено строк:   %d" % deleted_rows)
    log("Осталось папок:  %d" % remain_folders)
    log("Осталось строк:  %d" % remain_rows)
    log("Освобождено:     %.2f MB (%.3f GB)" % (size_old / 1048576, size_old / 1073741824))
    if errors:
        log("Ошибки удаления (%d):" % len(errors))
        for e in errors:
            log("  " + e)
    log("VACUUM выполнен.")

    try:
        with open(REPORT, "w", encoding="utf-8") as fh:
            fh.write("\n".join(_lines) + "\n")
        log("Отчёт сохранён: %s" % REPORT)
    except Exception as e:
        log("[!] Не удалось сохранить отчёт: %s" % e)
    return 0


if __name__ == "__main__":
    sys.exit(main())
