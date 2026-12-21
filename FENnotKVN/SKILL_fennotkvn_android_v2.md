---
name: fennotkvn-android-v2
system: FENnotKVN
description: Use when: Android FENnotKVN v2.0 — сборка/тесты на ПК без AVD (Robolectric/Mockito, JDK17), byedpi+VpnService (MTU, NetworkCallback, DNS/IPv6), мульти-протокол через libbox.aar / AndroidLibXrayLite (XHTTP), баттл-проверки DeepSeek.
when: FENnotKVN Android, android/, MainActivity.kt, ByeDpiVpnService.kt, libbox.aar, libv2ray, XHTTP, anytls, hysteria2, tuic, Robolectric, ShadowVpnService, gradlew, JDK17, MTU, NetworkCallback, setUnderlyingNetworks, DeepSeek battle
priority: high
date: 18.12.2026
executor: Kilo
---
# FENnotKVN — Android v2.0 (проект + ПК-тесты + баттл)

> Закон `.clinerules`; индекс `SKILL_fennotkvn_index.md`; грабли `SKILL_fennotkvn_grabli.md`; замер линии `SKILL_fennotkvn_line_probe.md`; транспорты `SKILL_fennotkvn_transports.md`.

## 1. Домен
Android-приложение `D:\AI\tools\FENnotKVN\android\` — форк `io.github.dovecoteescapee.byedpi`: локальный DPI (`byedpi`/ciadpi через JNI) + встроенный sing-box (`libbox.aar`) для T01/T02; цель v2.0 — мобильные сети РФ, мульти-протокол и встроенный «Тест линии» с автоподбором.

## 2. Факты проекта (18.12.2026)
- `app/build.gradle.kts`: namespace/applicationId `io.github.dovecoteescapee.byedpi`, compileSdk 34, minSdk 21, target 34, versionName 1.0.1; AGP 8.3.0, Kotlin 1.9.22; CMake 3.22.1 (NDK), jniLibs hev-socks5-tunnel.
- Ключевые файлы: `activities/MainActivity.kt` (20.8 KB, `StrategyAutoSelector`, `checkStrategies`), `services/ByeDpiVpnService.kt` (12.5 KB), `core/TProxyService.kt`, `core/SingBoxConfig.kt` (11.6 KB, vless/trojan/wireguard), `diag/LineDiag.kt` (новый v2), `app/libs/libbox.aar` (63 MB, sing-box 1.14).
- `assets/strategies.json`: только engine=ciadpi (C01–C05, P06–P10), P08 уже использует `--auto torst`.
- `ByeDpiVpnService.startTun2Socks`: tun2socks `mtu: 8500` (внутренний буфер hev), `socks5.udp: udp`; `createBuilder` НЕ вызывает `setMtu`.
- `createBuilder`: addAddress 10.10.10.10/32, addRoute 0.0.0.0/0, excludeRoute 10/8,172.16/12,192.168/16 (API 33+), addDnsServer(dns IP), addDisallowedApplication.

## 3. ПК-тесты без AVD (ФАКТ)
- На ПК только JDK 25 → AGP 8.3/Gradle 8.4 падают (`BUILD FAILED ... 25.0.4`). Нужен **JDK 17**: `D:\AI\tmp\temurin17\jdk-17.0.21.1+2` (Temurin 17.0.21.1, скачан с Adoptium).
- Команда тестов: `gradlew.bat -Dorg.gradle.java.home=D:\AI\tmp\temurin17\jdk-17.0.21.1+2 :app:testDebugUnitTest --no-daemon --console=plain` → BUILD SUCCESSFUL (compileDebugKotlin проходит).
- Сборка: `:app:assembleDebug`; инструментальные — `:app:connectedDebugAndroidTest` (нужен AVD/телефон).
- **Robolectric 4.11.1**: `javap shadows-framework` → `ShadowVpnService` содержит ТОЛЬКО `prepare(Context)`, `setPrepareResult`, `protect`, `reset`; **VpnService.Builder (setMtu/addRoute/excludeRoute/addDnsServer/addAddress) не шэдоуится**. Проверка — рефакторинг в `internal fun applyVpnConfig(builder,...)` + Mockito-мок Builder (mockito-core/mockito-inline).
- `NetworkCallback`: `ShadowConnectivityManager.getNetworkCallbacks()`, ручной `onAvailable/onLost`; `setUnderlyingNetworks` — мок/spy VpnService или `NetworkMonitor(vpnService)`.
- `tun2socks` на JVM не проверить (нет TUN) — только сборка конфигурации и факт вызова нативного старта; реальный туннель — телефон/эмулятор (AVD запускает владелец, не агент: grabli §5).
- `gradlew --no-daemon` обязателен: daemon падал `BindException: Address already in use` (FileLockCommunicator).

## 4. Мульти-протокол на Android (ФАКТ/ПРЕДПОЛОЖЕНИЕ)
- `libbox.aar` = sing-box 1.14 (README_libbox). API подтверждён `javap`: `io.nekohasekai.libbox.Libbox`, `PlatformInterface.openTun(TunOptions): int`, `BoxService.start()/close()`. anytls/hy2/tuic в sing-box 1.14 есть (бинарные токены), при полной сборке libbox принимает эти outbounds — ПРЕДПОЛОЖЕНИЕ, проверить `Libbox.newService()` на unknown outbound.
- `openTun` вызывается только при наличии `tun` inbound в конфиге; иначе VPN-слот не занимается.
- **XHTTP/SplitHTTP в sing-box 1.14 НЕТ** (`splithttp=0`); нужен отдельный `AndroidLibXrayLite` (`libv2ray.aar`, `InitCoreEnv`, `NewCoreController`, `StartLoop(config, tunFd)`). Один VPN-слот: TUN держит один движок, второй — SOCKS (вариант A: libbox TUN + libxray SOCKS; предпочтительно).

## 5. Настройки VpnService (согласовано)
- **MTU 1400** явно в `createBuilder` (`setMtu(1400)`), fallback 1280; `mtu: 8500` в tun2socks — внутренний буфер, не путать.
- **NetworkCallback**: `registerDefaultNetworkCallback` (API 24+) → `setUnderlyingNetworks(arrayOf(network))` на onAvailable, `null` на onLost; unregister при остановке; permission `CHANGE_NETWORK_STATE`.
- **DNS**: `VpnService.Builder.addDnsServer` принимает только IP, не DoH/DoT URL. DoH — в sing-box `dns`/tun2socks, не в Builder. Защита от утечек: DNS внутри туннеля, `addDisallowedApplication` для своего пакета.
- **IPv6**: по умолчанию выключен (на линии РФ IPv6 часто нет); при включении — `addAddress fd00::1/128` + `addRoute ::/0`, иначе утечки.

## 6. Баттл с DeepSeek — проверенные тезисы
- R1: mtu 8500/нет setMtu, StrategyAutoSelector, DNS 1.1.1.1, addDisallowedApplication, udp:udp — ПОДТВЕРЖДЕНО. `-q/--block-quic` — ОПРОВЕРГНУТО (`-q=--disoob`, блок UDP = `-U/--no-udp`). `--split-tls-record` — ОПРОВЕРГНУТО (нет флага). `--proto/--pf/--udp-fake` — ПОДТВЕРЖДЕНО.
- R2: план Android line_diag (coroutines, Network.getByName, SSLSocket+SNIHostName, DatagramSocket, PortUnreachable) — ПОДТВЕРЖДЕНО как стандартные API.
- R3: Robolectric не покрывает Builder (javap) — ПОДТВЕРЖДЕНО; Mockito-рефакторинг — верно.
- R4: libbox API/openTun — ПОДТВЕРЖДЕНО (javap); XHTTP только через libv2ray — ПОДТВЕРЖДЕНО (sing-box splithttp=0).
- Формат баттла: 1 вопрос за сообщение, каждый ответ с вердиктом; при NO_POST_FACTUM — повтор отправки; pult 11520 при PULT_UNAVAILABLE — перезапустить `python -X utf8 bridge_http.py`.

## 7. Крах-протокол
- Сборка падает на `25.0.4` → задать `-Dorg.gradle.java.home=<Temurin17>`.
- Gradle daemon `BindException` → `--no-daemon`, `gradlew --stop`.
- Robolectric `VpnService.Builder` NPE/пустые вызовы → рефакторинг в internal-функцию + Mockito.
- `libbox` unknown outbound → AAR собран без тега; пересобрать или не использовать протокол.
- XHTTP `unknown transport type` → нужен libv2ray.aar (Xray), не libbox.
- Не запускать два движка с `tun` inbound одновременно (второй отзовёт VPN).

## 8. Связи
`fennotkvn_grabli` §5 (AVD не запускать агенту), `fennotkvn_line_probe` (алгоритм зондов), `fennotkvn_transports` (какой движок), `IDE\SKILL_ide_chrome_bridge` (баттл).

## 9. Баттл R5–R10 и реализация v2.0 (18.12.2026)
- R5: `VpnService.Builder.addDnsServer` принимает только числовой IP — ПОДТВЕРЖДЕНО; `dns_mode`/`dns_address`/`hijack-dns` есть в sing-box 1.14.7 (сканирование бинарника: 1/1/2) — ПОДТВЕРЖДЕНО. DoH — в sing-box/`hev mapdns`, не в Builder.
- R6: нет IPv6-адреса/маршрута/DNS → Android блокирует IPv6 (fail-closed) — ПОДТВЕРЖДЕНО; текущий `ipv6_enable=false` корректен.
- R7: `setMtu` не вызывается; `mtu:8500` — буфер hev, не MTU TUN; дефолт Android 1500; GTP-U съедает запас → **1400** (fallback 1280) — ПОДТВЕРЖДЕНО (код+docs); конкретное 1408 — ПРЕДПОЛОЖЕНИЕ.
- R8: в VPN default network = сам VPN; underlying ищется `NetworkRequest` с `NET_CAPABILITY_NOT_VPN`; callback снимать при stop — ПОДТВЕРЖДЕНО (docs).
- R9: флаги ciadpi реальны, но `-A ssl_err`, `-A torst,sid_inv,alert`, `-Q 1` — ОПРОВЕРГНУТО (help: `-A <t,r,s,n>`, `-Q rand|orig|msize`); в пресетах использовать безопасное подмножество (`-A t,r,s`, без `-Q 1`).
- R10: ПК-схема: Robolectric UI (ShadowRadioGroup/ShadowLooper) + чистый `bestMode` + `sing-box check`/`ciadpi --help` + adb-скрипт.
- **Реализовано:** `diag/LineDiag.kt` (DNS/TCP/TLS/UDP/IPv6, `bestMode`→C02/M01/T01/T02), `core/VpnTuning.kt` (TUN_MTU 1400), `core/NetworkMonitor.kt` (NOT_VPN), `setMtu(1400)` + start/stop монитора в ByeDpiVpnService, `CHANGE_NETWORK_STATE`/`ACCESS_NETWORK_STATE`, anytls/hy2/tuic в `SingBoxConfig`, пресеты M01–M05, кнопка «Тест линии» + автовыбор режима, `test_phone_adb.bat`, JDK17 закреплён в `gradle.properties`.
- **Проверка:** `:app:testDebugUnitTest :app:assembleDebug --no-daemon` → **BUILD SUCCESSFUL**; APK `app-debug.apk` 81 034 217 B, `versionName=2.0.0`, `versionCode=3`, permissions INTERNET/ACCESS_NETWORK_STATE/CHANGE_NETWORK_STATE; `LineDiagTest` 7 тестов PASS.

## 10. Единый тестовый инструмент Android (18.12.2026)
- `D:\AI\tools\FENnotKVN\test_android.py` + `TEST_ANDROID.bat`: `--mode pc` (по умолчанию) — 4 проверки в один запуск: (1) `:app:testDebugUnitTest`; (2) пресеты M01–M05/C02–C03 через `windows\bin\ciadpi.exe <args> --help` (PASS если rc=0 и нет `unknown option`); (3) `sing-box check` для Reality/AnyTLS/Hy2/TUIC/hijack-dns; (4) `:app:assembleDebug` + `aapt` проверка `versionName 2.0.0` и `CHANGE_NETWORK_STATE`. Отчёт: консоль + `data\log\test_android.log`.
- `--mode phone`: adb install/am start, logcat без `FATAL EXCEPTION`, `tun0 mtu 1400`, `dumpsys connectivity` UnderlyingNetworks, private_dns_mode.
- **ФАКТ:** `ciadpi -T/--timeout` принимает только целое (сек): `-T 2.5` → `invalid value: -T 2.5`; в M03/M04 исправлено на `-T 2`.
- Живой прогон 18.12: **4/4 PASS**, APK 81 087 698 B; `TEST_ANDROID.bat` exit 0.
- **Обновление поверх:** `versionCode=3 > 2`, пакет тот же `io.github.dovecoteescapee.byedpi`; APK подписан debug-ключом (`CN=Android Debug`, SHA-256 `5393…a568`). Установка поверх сохраняет данные (SharedPreferences: `dns_ip`, `ipv6_enable`, `bypass_ru`, `tunnel_profile`, `byedpi_cmd_args`), но только если прежняя сборка подписана ТЕМ ЖЕ debug-ключом; официальный release/другой ключ → `INSTALL_FAILED_UPDATE_INCOMPATIBLE` (нужен uninstall, данные теряются).
- **Ключ подписи закреплён:** `android/keystore/fennotkvn-debug.keystore` (alias `androiddebugkey`, store/key `android`), бэкап `D:\AI\keys\fennotkvn-debug.keystore` + `D:\AI\keys\README_signing.md`; `build.gradle.kts` использует его через signingConfig `fennotkvn`, если файл есть; `android/keystore/` в `.gitignore` (не коммитить). Без ключа на другом ПК debug-подпись другая → обновление поверх ломается.

## 11. UI-фиксы после скрина «не влезает / яйцо» (R1–R5, 18.12.2026)
- **R1 (скролл):** корень `activity_main.xml` → `ScrollView` (`fillViewport=true`, `clipToPadding=false`, `paddingBottom=16dp`), внутри `RelativeLayout` `wrap_content` + `gravity=center_vertical`; у `brand_text` убран `layout_alignParentTop`; цепочка `layout_below` сохранена. Причина обрезки: старый `match_parent`+`center_vertical` уводил высокий контент в отрицательный offset.
- **R2 (NPE):** `ActivityThread.deliverResultsIfNeeded` NPE `Bundle.getString` — из-за результата с `data/extras == null`. Фикс: `logsRegister` проверяет `resultCode==RESULT_OK` и `it.data?.data` до запуска корутины; `vpnRegister` + флаг `vpnPrepareInFlight` против двойного `launch`.
- **R3 (статус):** разделены «режим» (`DPI/T01/T02`, `profileLabel`) и «стратегия» (`active_strategy`, `activeStrategyLabel`); `strategy_none` = «не выбрана» (было «не найдена»).
- **R4 (картинка):** «яйцо/глаз» = обрезка планет-кадра старым layout, НЕ fade. Ассеты `assets/planet/f000…f179.webp` корректны. Фикс: `BUSY` сначала показывает `f000.webp`, затем loop; `planetFrameBitmap.takeIf { width>=32 && height>=32 }` (пустой `fade00` не затирает); `planetImage` 200dp + `scaleType=fitCenter`.
- **R5 (проверка):** Robolectric-инварианты: корень ScrollView + fillViewport, inner RelativeLayout wrap_content, planetImage 200dp/FIT_CENTER, наличие `line_diag_button`/`t02_import_button`; телефон — uiautomator bounds + скриншот.
- **Проверка:** `TEST_ANDROID.bat` → **4/4 PASS**, APK 82 184 923 B опубликован в `dist\FENnotKVN-debug.apk`.

## 12. Краш FGS `ForegroundServiceDidNotStartInTimeException` (18.12.2026)
- Симптом: `FATAL EXCEPTION: main ... Context.startForegroundService() did not then call Service.startForeground(): ByeDpiVpnService`; стек `MainActivity.start:399 → ServiceManager.start:20`.
- Причина: `ByeDpiVpnService.onStartCommand` запускал `lifecycleScope.launch { start() }`, а `startForeground()` вызывался только после `startEngine()`+`startTun2Socks()` (>5 c на холодную); STOP-ветка не вызывала foreground вовсе.
- Фикс: `startForeground()` **первым делом** в `onStartCommand` для всех action; повторный в `start()` убран; флаг `starting` против двойного тапа; `stop()` → `stopForeground(STOP_FOREGROUND_REMOVE)` (API24+) перед `stopSelf`; `onRevoke` безопасен. Манифест уже содержит `FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_SPECIAL_USE`, `foregroundServiceType="specialUse"`.
- Проверка: APK пересобран, в DEX присутствует строка `already connected/starting`; `TEST_ANDROID.bat` 4/4 PASS. Устройство: холодный старт Connect → нет FGS-краша; Disconnect → уведомление исчезает.

## 13. VLESS XHTTP на Android (AndroidLibXrayLite) + глубокие ПК-тесты (20.12.2026)
- **libv2ray.aar:** официальный релиз `2dust/AndroidLibXrayLite v26.12.11` (62 MB) → `android/app/libs/libv2ray.aar` (в git не коммитится, `*.aar` в .gitignore); API подтверждён `javap`: `Libv2ray.initCoreEnv`, `Libv2ray.newCoreController`, `CoreController.startLoop(config, tunFd)`/`stopLoop`, `CoreCallbackHandler`.
- **Конфликт AAR:** `libbox.aar` и `libv2ray.aar` несут одинаковые `go.Seq`/`go.Universe` (gobind) → `checkDebugDuplicateClasses`. Фикс: из `classes.jar` libv2ray вырезаны `go/*` (12 классов), `libv2ray/*` и `.so` сохранены; AAR перепакован (60.2 MB). `go.Seq` берётся из libbox.
- **minSdk:** libv2ray требует **24** → `minSdk = 24`.
- **XrayConfig.kt:** парсит `vless://...type=xhttp|splithttp|ws|grpc`, генерит нативный JSON (socks-in :1081, vless outbound, xhttpSettings, DoH, geoip:private→direct). `allowInsecure` удалён в xray 26.x → `verifyPeerCertByName`.
- **XrayBridgeEngine.kt:** `startSocks()` (канон Variant A, tunFd=0, SOCKS 1081) и `startTun()` (fallback, libv2ray владеет TUN). В `ByeDpiVpnService.startTun2Socks`: если в prefs есть `xray_config`+`xray_xhttp` → `startTun`, иначе tun2socks; `stopTun2Socks` → `XrayBridgeEngine.stop()`.
- **Импорт:** `MainActivity.promptImport` при `vless://...type=xhttp` сохраняет `xray_config` и флаг `xray_xhttp`; иначе сбрасывает. `validateNodeInput` принимает anytls/hy2/tuic.
- **Тесты (JVM/Robolectric):** `XrayConfigTest` (генерация XHTTP), `MainLayoutRegressionTest` (ScrollView/fillViewport, planet 200dp/FIT_CENTER, кнопки), `LineDiagTest` (bestMode/MTU). **Сервисный тест невозможен на JVM**: конструктор `ByeDpiVpnService` инициализирует `ByeDpiProxy` JNI (`UnsatisfiedLinkError: no byedpi`) → lifecycle FGS проверять только инструментально/adb.
- **test_android.py:** добавлен `android XHTTP config via xray -test` (5 проверок в pc); phone-режим ставит `dist\FENnotKVN-debug.apk`, чистит logcat, ловит `FGS`/`FATAL`, `tun0 mtu 1400`, `UnderlyingNetworks`.
- **Сборка:** `TEST_ANDROID.bat` → **5/5 PASS**, APK ~176 MB (два Go-движка, native libs); ABI оставлены `arm64-v8a`/`armeabi-v7a` (x86 убраны для размера).

## 14. Приёмка 21.12.2026: UI ок, тест линии под VPN
- Скриншот 21.12: UI исправлен — планета целиком, скролл работает, статус «не выбрана».
- «Тест линии» при **активном VPN** показал DNS FAIL / TCP TIMEOUT / TLS DROP / UDP:53 TIMEOUT / IPv6 true → замер идёт через туннель и не отражает линию. Фикс: `LineDiag.Result.vpnActive` (детект `TRANSPORT_VPN` в `ConnectivityManager.allNetworks`), в диалоге предупреждение «VPN активен…», а «ОК» не применяет режим при активном VPN.
- `E ActivityThread: fail in deliverResultsIfNeeded NullPointerException Bundle.getString` на 16:26/16:28 — **фреймворк/MIUI**, без app-фреймов, не FATAL; наши launcher-ы уже guard-ят `resultCode/data`, подавить из приложения нельзя (шум, не краш).
- IPv6 на мобильной сети может быть `true` (в отличие от домашней линии) — учитывать при автоподборе.
- Проверка: `TEST_ANDROID.bat` → **5/5 PASS**, APK 176 263 147 B опубликован.
