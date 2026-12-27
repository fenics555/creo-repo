# SKILL_prog_3d_viewer_edges (reference)

> Нарезка F-3 (проход 5, 27.12.2026): main [SKILL_prog_3d_viewer_edges.md](../SKILL_prog_3d_viewer_edges.md) — оглавление и якоря; сюда перенесено дословно: §7–§9.
## 7. Итоговое решение батла (18.12.2026, раунды 8–11)
- **Исправление моего тезиса:** «экспорт flat-shaded, smooth-групп нет» — опровергнуто: из 7632 групп flat (нормаль вершины == нормаль плоскости группы) 2031, smooth 5601 (`D:\AI\tmp\log\urn\kilo\3d_battle\flat_shading2.txt`). Per-vertex нормали есть и несут признак группы; `creaseAngle|smooth|convergenceAngle` по 12 файлам — 0 совпадений; `normalIndex` — 316 совпадений; mapping только по normalIndex (pin: points=186, normals=204).
- normalIndex-тест shared-рёбер: 10787 shared, из них 3775 дают совпадающие нормали в общих вершинах = интра-групповые швы (их надо убирать); расхождение с geometric30 — 4273 (39.6%), на pin 236 facet-границ порог 30° скрыл ошибочно.
- **Механизм (итог):**
  1. build-time: читать `Normal` + `normalIndex`; в `lines` оставлять только **границы smooth-групп** (пропускать рёбра, где normalIndex совпадает в общих вершинах) — детерминировано, не зависит от ракурса;
  2. per-frame: рисуем, если silhouette (`s1*s2 < 0`) или граница группы, и ребро не окклюзировано; `widget3d.js:52` DEPTH_TEST уже есть, порядок faces→lines (`:107–108`) правильный; `depthFunc`/`polygonOffset`/`CULL_FACE` в файле нет → для линий LEQUAL + bias ~5e-4;
  3. dihedral 25–35° — только fallback, когда нормалей в данных нет;
  4. `battle_render.py:39–47` привести к тому же критерию, иначе эталон и JS расходятся; wire mode (`widget3d.js:93–98`) — отдельный, по умолчанию выключен.
- **Хранилище (факты):** `mesh_codec.py` — канала нормалей нет (decode: flag/bbox/n_verts/n_faces/n_lines/verts/faces/lines/colors/size, `:174–178`); `mesh_builder.py` store() пишет blob + счётчики (`:577–589`), `COLS` без нормалей (`:35–36`); Normal/normalIndex парсером не читается (0 совпадений). Признак группы требует правки парсера; при фильтрации на build-time формат S3D2 не меняется.
- **Право владельца:** правки `mesh_builder.py` и `widget3d.js` не выполнены — ждут команды.
- Субагенты направления (по `IDE\SKILL_ide_subagent_orchestration.md`): замеры выполняются субагентом по одному за ход; вход — один скрипт/файл, выход — строки фактов без выводов.

## 8. Итог батла (раунды 12–15, 18.12.2026, DeepSeek) — внедрено
- **Канон (согласован и зафиксирован в коде):** build-time — `Normal`+`normalIndex` → smooth-группы union-find (`mesh_builder.py` `_smooth_groups`), `lines` = границы групп + single-face; S3D3 = `S3D3`+flag+bbox(24)+varint nV,nF,nL,n_colors,n_groups+zlib(verts,faces,lines,colors,groupIndex[nF]). Per-frame в трёх вьюверах: edge→(fA,fB), рисуем single / groupIndex(fA)≠groupIndex(fB) / silhouette `s1*s2<0`; DEPTH_TEST+LEQUAL; bias 5e-4 только на lines; CULL_FACE OFF; порядок faces→lines.
- **Порог 25° — только fallback** (при отсутствии ni): калибровка (`calib12.txt`): pin T25 risk=64; gdf-02 T25 risk=36/mismatch=100, T30 risk=46/52 (минимум), T35 risk=116/120; m12x12 risk=0 при ni; миф «0 нормалей на m12x12» опровергнут.
- **Per-vertex тест** (`per_vertex.txt`): flat 2085, smooth 4481, mixed 1066, skipped 305 из 7632 групп; first-vertex flat недооценивал +54.
- **Bias-окно (факт):** 5e-4 в сжатых единицах при sz=0.25 = ≈0.13% габарита (clip Z-диапазон 0.388); при 50 мм ≈0.1 мм. Эмпирика depth-buffer: линия за гранью на 2e-4 проходит (просвет), на 1e-3 — нет; окно = ровно bias. При тонкостенных <0.2 мм — снижать до 2e-4.
- **`n_groups=0` — ВАЛИДНОЕ состояние** (S3D3 без нормалей); вьювер обязан: ni есть → dihedral 25°, нет → silhouette+single-face только. В коде реализовано.
- **Эмпирика визуала (offline depth-buffer, exact LEQUAL+bias):** изо 5083 выбрано/3704 px, сверху 5007/2781, сбоку 4962/3197; baseline «все рёбра» 20392/17681 (шум tessellation, который алгоритм убирает); пропорция кандидатов 20.8% и скрытие ~27% согласованы с раундами 7–8. Скрин-проверка Kilo глазами: чистые границы групп+силуэты, цвета сборки (yellow/teal/ochre + DEFAULT_RGB) корректны.
- **Грабля моста:** `send --files` не прикрепляет файлы (ext-transport игнорирует); правильно — `send_files --paths "…;…"` + отдельный `send` текста. После доставки чипов DeepSeek читает PNG: визуальный вердикт Раунда 18 (sha256 e1811e03, 18.12.2026) — 6/6 ✔: шум tessellation убран, границы групп без пропусков, силуэты непрерывны, окклюзия работает, цвета соответствуют свежему VRML (отсутствие teal = отдаётся новый S3D3), артефактов нет. Разведение терминов: inheritance (parent Appearance → child) vs fallback DEFAULT_RGB (в сборке 0 Appearance → gri-01/02/m12x12 = (122,138,153) как fallback, не наследование).
- Пересборка `DF-401-002.s3d`: nV=6722, nF=13162, nL=7115, n_groups=310, size 153448→125177 (факт диска 20.12.2026), roundtrip OK; тесты codec 10/10, builder 12/12, smoke 8/8 — зелёные на 18.12.2026.

## 9. Повтор замера


Скрипты: `D:\AI\tmp\battle_view_switch.py`, `battle_view_dependence.py`, `battle_coplanar_measure.py`, `battle_dihedral_dist.py`, `battle_fact_test2.py`, `battle_render.py` (эталон рёбер). Выходы — `D:\AI\tmp\log\urn\kilo\3d_battle\`. Отчёт батла — `D:\AI\tmp\log\reports\REPORT_3D_battle_DeepSeek_2026-12-17.md`. Тесты plm_reader (зелёные на 18.12.2026): `test_v195_names.py`, `test_links_channels.py`, `test_mesh_builder_v247.py`, `test_mesh_codec_v247.py`.

