---
name: fennotkvn-grabli
system: FENnotKVN
description: Use when: грабли и подводные камни FENnotKVN — @ перед .bin, @ в hostlist, DNS-блок/DoH, Embeddable Python, AppUserModelID, AVD, UDP WARP, запрет промежуточных сборок.
when: FENnotKVN, грабли, gotcha, winws, dpi-desync, hostlist, DoH, sing-box, embeddable python, pth, AppUserModelID, AVD, WARP, UDP, сборка
priority: high
date: 05.12.2026
executor: Kilo
---
# FENnotKVN — грабли (сводка проекта)

> Закон `.clinerules`; индекс направления `FENnotKVN\SKILL_fennotkvn_index.md`; T01 — `SKILL_fennotkvn_t01.md`.

## 1. Движок DPI (winws / ciadpi)
- **`@` обязателен** перед бинарным файлом: `--dpi-desync-fake-tls=@files/...` (без `@` winws читает как текст).
- **`@` ЗАПРЕЩЁН** в `--hostlist=files/list-youtube.txt` (путь без `@`).
- Пути `files/...` — относительно `cwd` (запуск из `windows\`), не относительно exe.
- WinDivert требует **прав администратора**; ciadpi — нет. W01 — прозрачный DPI без системного прокси; прогрев автотеста `2.8 с`.

## 2. Туннель sing-box 1.14 (T01)
- **DNS-блок:** `www.instagram.com`/`www.facebook.com` не резолвятся системным DNS → обязательна секция `dns` с remote DoH через туннель: `{"type":"https","detour":"warp"}` + `strategy: "ipv4_only"` (`REMOTE_DOH_DNS_20261204`).
- **Валидация outbound:** полный конфиг/невалидный тип в `outbounds` → `unknown outbound type:`. Guard `validate_outbound_type` (`OUTBOUND_TYPE_GUARD_20261204`).
- **`fp` vs `fingerprint`:** в VLESS-ссылках uTLS-отпечаток — параметр `fp` (иначе Reality без uTLS).
- **`route.final="direct"`** требует явного outbound `{"type":"direct","tag":"direct"}` (иначе `default outbound not found: direct`).
- **Стенд rdns ≠ production:** `probe_ab_live.py` резолвит DNS на узле (`rdns=True`), production-проба (urllib через HTTP-прокси) — локально; успех стенда НЕ доказывает production-путь.
- **WARP:** регистрация `/v0a2483/reg` через C03 работает; WG-туннель режется по UDP (2408/500/1701, IPv6) → не поднимается. Старый `/v0a2158/reg` закрыт (400).
- **Публичные узлы:** 0/59 по всем типам (TCP-порт открыт, туннель мёртв). Ставка — свой ключ.
- **Префильтр:** параллельный TCP-скан по ВСЕМ узлам (`COLLECT_CAP=5000`, `T01_TCP_PREFILTER_20261204`), не 25 сырых.

## 3. Embeddable Python (runtime\)
- В `runtime\python314._pth` обязательна строка `..`.
- В `fennotkvn_gui.py` — вставка каталога скрипта в `sys.path` до импорта соседних модулей.
- Запуск из любого cwd; `pip` есть (`python -m pip`).

## 4. Windows GUI
- **Иконка на панели задач:** `ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("FENnotKVN.Client.1")`.
- **Долгий автоподбор** T01 — в фоне (`root.after`), иначе окно «не отвечает» (`T01_ASYNC_FETCH_20261205`).
- **Системный прокси:** страховка `proxy_backup.json` + чистый откат.
- **`python -c` в консоли запрещён** (`.clinerules` §4.5) — только скрипт-файл.

## 5. Android / эмулятор
- **AVD:** не запускать графический эмулятор из агента при работающей локальной LLM (OOM); лимиты `-memory 2048 -gpu swiftshader_indirect`.
- **`libbox.aar`** нет в ассетах релиза sing-box (только APK/CLI); собирается (`make lib_android`) — условная зависимость.
- Android-белый список byedpi — ASCII (`.рф`/`.su` только в sing-box rules).

## 6. Процесс / сборка
- **Запрет промежуточных сборок:** APK/Portable/`subtree split` — один раз в финале по таблице evidence (~20 мин на цикл).
- **git subtree:** экспорт `git subtree split --prefix=FENnotKVN`, не трогая общий `origin` (`D:\AI\tools`).
- **Массовая правка:** dry-run + `git diff`.

## 7. Патч v1.0.1 (05.12.2026) — что стоило ходов
- **Android «NPE» на старте — не про `!!`.** В `MainActivity.kt` нет `!!`, ID биндинга совпадают с `activity_main.xml`; падают НЕ они, а негарантированные вызовы `onCreate`/`onResume`: `MainSettingsFragment.setTheme()` бросает `IllegalStateException` на невалидном `app_theme`, а `Mode.fromString` бросал `IllegalArgumentException` на неизвестном режиме. Лечение: `runCatching` вокруг инициализации темы/стратегий, `updateStatus` через обёртку с `try/catch`+лог, `Mode.fromString(name: String?): else -> VPN` (без throw), `if (::binding.isInitialized)` в `stopPulse`/`stopPlanet`/`renderProbesHint`/`onDestroy`.
- **`java.util.Base64` = API 26+** (minSdk 21) → `NoClassDefFoundError` на старых устройствах. Только `android.util.Base64`.
- **`app_name`** в `res\values\strings.xml` был `ByeDPI` (папок `values-*` нет) — бренд `FENnotKVN`.
- **Windows GUI: дёрганье анимации при СТАРТ.** `start()`→`_start_with_node`/`_start_auto` шли в главном потоке: Popen + прогрев 2.8 с + `netsh fw_add` + PAC замораживали `root.after(...)` → fade и планета рвутся. Лечение: тяжёлое (прогрев, netsh, PAC) — в `Thread(daemon=True)`; переход в ACTIVE — только `self.root.after(0, ...)`; `after` в фоне оборачивать `try/except` (в тестах нет mainloop → `RuntimeError: main thread is not in main loop`).
- **`netsh show rule` в `update_indicators` каждые 300 мс** — отдельная причина рывков. Статус QUIC-правила вынесен в фоновый поллер `_poll_fw_rule` (кэш `self._fw_rule_on`).
- **🔴 КОРЕНЬ «дёрганья»/обрыва анимации планеты (главный баг 05.12):** `drain`→`update_indicators()` зовёт `planet.set_state("ACTIVE"/"BUSY")` **каждые 300 мс**, а `set_state` всегда сбрасывал `self.f_idx = 0` → ни ACTIVE-вращение, ни BUSY-фейд не проходили полный цикл: планета «мигала», оборот обрывался. Лечение (`STATE_NO_RESET_20261205`): в `set_state` ранний выход `if name == self.state: return` — сброс кадра только при СМЕНЕ состояния, а не при каждом поллинге.
- **Паритет 3 ОС (единый стандарт Выключено/Подключение/Активно).** Android: `startConnecting`/`stopConnecting` (`ObjectAnimator` alpha 1↔0.3, `REVERSE`+`INFINITE`) на старте, затем `startPlanet` (rotation 0→360, 12 с) — оба гардят `if (anim != null) return`, сброс только при смене состояния. iOS: `PlanetView.applyState` с guard `appliedState` и `repeatForever` (0.9 с pulse / 12 с rotation). Правило одно: анимацию (пере)запускать только при СМЕНЕ состояния, а не на каждом тике/перерисовке.
- **Тесты жёстко завязаны на код:** S0 аварийно выходит, если жив чужой движок (`winws`/`ciadpi`) — перед прогоном гасить живой Portable/движок **по PID**; S7 ищет литерал `else 2.8` — сохранять его (константа `WARMUP_S` — отдельно, для GUI); S2 читает `app.proc` сразу после `app.start()` — Popen оставлять синхронным, в фон уводить только прогрев/netsh/PAC.
- **Чистый Portable:** пересборка `robocopy windows → dist\FENnotKVN_Portable /MIR /XF pre_* /XD tests backup __pycache__ settings`; проверки `pre_*=0`, `warp_profile.json=0`, `D:\AI\=0` (правка README: путь лога — относительный `data\log\`).

## 8. Android: 2 реальных краша (v1.0.1, воспроизведены на AVD)
- **🔴 NPE при запуске.** `activity_main.xml` использовал M3-виджет `com.google.android.material.materialswitch.MaterialSwitch` на **M2-теме** `Theme.MaterialComponents.DayNight.DarkActionBar` → при первом measure `SwitchCompat.makeLayout` кидает `NullPointerException: CharSequence.length() on null` (M3-стиль на M2-теме не резолвится). Лечение: M2-совместимый `com.google.android.material.switchmaterial.SwitchMaterial` (view-binding тип меняется сам; `isChecked`/`setOnCheckedChangeListener` остаются). Симптом владельца: «не стартует, NPE».
- **🔴 Нативный SIGABRT при старте VPN (tun2socks).** `core/TProxyService.kt` (JNI `libhev-socks5-tunnel.so`): натив в `JNI_OnLoad`/`RegisterNatives` регистрирует **`TProxyStartService(Ljava/lang/String;I)Z`**, **`TProxyStopService()Z`**, **`TProxyIsRunning()Z`**, **`TProxyGetStats()[J`**. В Kotlin не было возврата (`()V`) и вовсе отсутствовал `TProxyIsRunning` → `NoSuchMethodError` → `JNI NewGlobalRef … pending exception` → `SIGABRT`. Лечение: точные сигнатуры. **Как узнать требуемое:** вытащить строки из `.so` (`TProxy*` и `\(.*\)` — таблица `RegisterNatives`), а не гадать.
- **Проверка Android без телефона:** AVD `FENnotKVN_AVD` (android-34 google_apis x86_64). Холодный boot на software-GPU/загруженной машине очень долгий; `-wipe-data` лечит убитый userdata; ставить/запускать/снимать лог только после `sys.boot_completed=1`; падение смотреть в `logcat -b crash -d`, UI — `screencap` → `pull`.
- **Ночная сторона планеты + тёмный фон приложения (07.12).** Обратная (ночная) сторона Земли — ЧЁРНАЯ (как в реальности): в `_build_planet_lighting` `light = 0.20 + 0.80*…`, `dark_alpha = int(205*((1-light)**1.25))`, цвет тени `(2,4,12)`; освещённая сторона — планета. (Промежуточный вариант «тёмно-синяя планета» владелец отверг.) Экран приложения приведён к фону Windows `#050D1E` (layout `android:background`, тема `android:windowBackground` + `colorOnSurface/textColorPrimary`), белый фон убран. **Грабля:** M3-`MaterialSwitch` на M2-теме НЕ слушает ни `android:textColor`, ни `setTextColor` — подпись вынесена отдельным `TextView` (`bypass_ru_label_text`). После правки рендера кадры перегенерены тем же скриптом в webp (Android+iOS).
- **Планета в приложении — 1:1 как в Windows (не изобретать!).** Источник истины — рендер `fennotkvn_gui.py` (`class LivingPlanetGalaxy`, `size=240, n_frames=180`, фон `BG_RGB=(5,13,30)`). Кадры отрендерены **тем же кодом** в `planet/*.webp` (lossless, 195 шт: `f000..f179` активные + `fade00..fade14` для «Подключение») и разложены в `android/app/src/main/assets/planet/` и `ios/FENnotKVN/planet/`. Android: `Handler`-цикл (fade 90 мс, f000..f179 110 мс), IDLE=кадр 0, `setImageBitmap` + recycle. iOS: `TimelineView(.animation)` + индекс кадра из прошедшего времени (та же скорость). Скрипт рендера: `D:\AI\tmp\log\urn\cline\render_planet.py` (`import fennotkvn_gui as g; p=g.LivingPlanetGalaxy(root,size=240,n_frames=180); p._render_one_pil(i)`; fade — `Image.blend(bg, base, a)`). Не рисовать планету заново и не крутить иконку — владелец требует АБСОЛЮТНО то же (цвет/скорость/кадры). *(исторический пример, файла может не быть)*

## 9. T02 — отдельный туннель (07.12.2026)
Задача: второй туннель, чтобы **не портить рабочий T01** (для сервисов, видящих страну узла — Gemini/OpenRouter).
- **`strategies.json`:** профиль `{"id":"T02","engine":"sing-box","args":["run","-c","settings/t02_config.json"],...}`.
- **`fennotkvn_win.py launch()`:** для sing-box нельзя всегда звать `ensure_warp()` — у T02 свой конфиг. Разбор `-c <path>` из args: если `warp_config.json` → `ensure_warp()`, иначе проверять существование файла.
- **GUI:** `_node_ready(p)` разводит готовность (T02 → `settings/t02_config.json`; иначе `wg.has_real_node()`); кнопка «Ключ / Ссылка T02» + `t02_save/t02_import` (конфиг `build_singbox(profile, bypass, tunnel_only=False)` → **полный туннель**); кнопка «Автоподбор узла T02» (`t02_auto` → `wg.fetch_free_tunnel_node`, как у T01); при старте T02 — системный прокси `127.0.0.1:1080` (весь трафик через узел), а не PAC как у T01.
- **Грабля:** ряд кнопок GUI переполняется — новую кнопку класть **отдельной строкой** (`tk.Frame(root)`), иначе уезжает за край.
- **DNS без утечки (T02):** `build_singbox(..., dns_resolver="remote")` → `route.default_domain_resolver = {"server":"remote"}` (DoH `1.1.1.1` через туннель). Иначе `local` = резолв доменов для маршрутов идёт через провайдера (утечка реального региона). T01/AUTO оставлены на `local`. Плюс узел T02 выбирать в **поддерживаемой стране** и не датацентр-IP (Google их режет).
- Оговорка: туннель меняет только **IP**; регион аккаунта сервиса и блокировка датацентр-IP остаются на стороне сервиса.

## 10. Состояние и дрейф (18.12.2026)
- **`T02` без конфига — это норма, не баг.** `settings/t02_config.json` в родной checkout отсутствует (`Test-Path=False`), генерится импортом ключа T02; `_node_ready` вернёт False до импорта. Не «чинить» созданием пустого конфига.
- **Дрейф дефолта:** `windows\settings\config.json` → `"active_profile":"W01"`, а скиллы (`index §22`) заявляют дефолт `AUTO`. Сверить и выровнять (один факт — один дом).
- **`winws2.exe` не подключён:** файл лежит в `bin\`, но engine `winws2` не встречается в `strategies.json` — продвинутый `--lua-desync/--out-range/--payload` не задействован.
- **`probes_top.json` устарел по googlevideo:** помечен «IP-blackhole», а живой замер 18.12.2026 = SNI-drop (TCP OK + TLS timeout) → fake-tls помогает (findings §12).
- **UDP-транспорты:** UDP:443 на линии фильтруется (UDP:53 отвечает) — «не поднимается» Hysteria2/TUIC/AmneziaWG не лечить перебором узлов (`fennotkvn_transports`).

## 11. Грабли v2.0 (18.12.2026)
- **`winws2` без Lua не стартует.** `--lua-desync` требует `files\lua\zapret-lib.lua` + `zapret-antidpi.lua`; `fennotkvn_win.launch` проверяет `--lua-init=@...` и мягко пропускает профиль, если файла нет. Скрипты скачаны с `bol-van/zapret-win-bundle` (`zapret-winws\lua`).
- **Xray socks inbound принимает и HTTP** — system proxy `127.0.0.1:1080` работает; но конфиг Xray иной, чем sing-box (`streamSettings`, не `outbounds[].tls`), не смешивать.
- **UDP-транспорты (hy2/tuic) не «чинить» перебором** — на линии UDP:443 фильтруется; проверять `line_diag` UDP сначала.
- **`line_diag` — отдельный модуль** (`windows\line_diag.py`), не импортирует tkinter/win; запускать в фоне через поток, результат — `root.after`.
- **Кнопки GUI:** «Тест линии» и «Применить лучший режим» — отдельная строка `diagrow` (§9), не в общий `panel`.
- **`xray.exe` в git не попадает** (`.gitignore: *.exe`) — на чистом checkout его кладут вручную из релиза; `geoip/geosite` коммитятся.
