import random
import sys

# 10 самых популярных паролей — чтобы check ругался, если сгенерировал такой
TOP10 = {"123456", "password", "12345678", "qwerty", "123456789",
         "12345", "1234", "111111", "1234567", "dragon"}

def make_password(length, use_digits=True, use_symbols=False):
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    pool = list(letters)
    if use_digits:
        pool += list("0123456789")
    if use_symbols:
        pool += list("!@#$%&*?-_")
    if not pool:
        return "ошибка: пустой набор символов"
    return "".join(random.choice(pool) for _ in range(length))

def is_weak(password):
    return password.lower() in TOP10

def help_cmd():
    print("new 12 — сгенерировать пароль длины 12")
    print("new 16 symbols — с символами !@#$%&*?-_")
    print("check <пароль> — проверить, не слабый ли")
    print("help — помощь, exit — выход")

def new_cmd(arg):
    parts = arg.split()
    length = 12
    use_symbols = False
    if parts and parts[0].isdigit():
        length = int(parts[0])
    if "symbols" in parts:
        use_symbols = True
    if length < 4:
        print("длина минимум 4")
        return
    pwd = make_password(length, use_symbols=use_symbols)
    print(pwd)
    if is_weak(pwd):
        print("предупреждение: пароль в списке популярных — сгенерируй ещё раз")

def check_cmd(arg):
    pwd = arg.strip()
    if not pwd:
        print("укажи пароль: check qwerty")
        return
    print("слабый: да" if is_weak(pwd) else "слабый: нет")

while True:
    line = input("> ").strip()
    if not line:
        continue
    parts = line.split()
    cmd, arg = parts[0], " ".join(parts[1:])
    if cmd == "new":
        new_cmd(arg)
    elif cmd == "check":
        check_cmd(arg)
    elif cmd == "help":
        help_cmd()
    elif cmd == "exit":
        break
    else:
        print("нет такой команды: help — список")
