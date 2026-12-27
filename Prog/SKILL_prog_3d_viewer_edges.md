---
name: prog-3d-viewer-edges
system: Prog
description: Use when: 3D-плеер/рендер S3D2, рёбра и видимость линий, силуэт, невидимые линии, цвета из VRML, проверка тезисов консилиума по визуализации деталей.
when: 3d viewer, рёбра, lines, silhouette, невидимые линии, coplanar seam, crease, dihedral, S3D2, mesh_builder, widget3d.js, battle_render, VRML Appearance, DEFAULT_RGB, tf7_delta, qConj, qLookAt, старт-камера, GetTransform(true)
priority: high
date: 21.12.2026
executor: Kilo
---

# 3D-VIEWER: РЁБРА, ВИДИМОСТЬ, ЦВЕТ (направление 3D_BATTLE)

> Нарезка F-3 (проход 5, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.
## Оглавление (references)
- [prog_3d_viewer_links_and_principle_formula_ref.md](references/prog_3d_viewer_links_and_principle_formula_ref.md) — §0–§2 (закон/карта, главный принцип с замерами, формула видимости per-frame)
- [prog_3d_viewer_color_grabli_occlusion_ref.md](references/prog_3d_viewer_color_grabli_occlusion_ref.md) — §3–§5 (цвет VRML, грабли направления, окклюзия-факты)
- [prog_3d_viewer_battle_decisions_ref.md](references/prog_3d_viewer_battle_decisions_ref.md) — §7–§9 (итог батла 8–11, итог 12–15 — внедрено, повтор замера)
- [prog_3d_viewer_exploded_camera_canon_ref.md](references/prog_3d_viewer_exploded_camera_canon_ref.md) — §10–§17 (разведка разнесёнок, S3D4 live-прогон, канон камеры V256, закон 1:1, аффинная дельта V262, проекция V263, паспорт PNG, конвейер `.s3d`; раздел 6 в blob отсутствует)

## 0. Ссылки (§0 — [ref](references/prog_3d_viewer_links_and_principle_formula_ref.md))
## 1. Главный принцип (подтверждено фактами) (§1 — [ref](references/prog_3d_viewer_links_and_principle_formula_ref.md))
## 2. Формула видимости ребра (для draw(), per-frame) (§2 — [ref](references/prog_3d_viewer_links_and_principle_formula_ref.md))
## 3. Цвет (VRML) — подтверждённое (§3 — [ref](references/prog_3d_viewer_color_grabli_occlusion_ref.md))
## 4. Грабли направления (§4 — [ref](references/prog_3d_viewer_color_grabli_occlusion_ref.md))
## 5. Вариант «не фильтровать, а закрашивать телом» (окклюзия) — факты (§5 — [ref](references/prog_3d_viewer_color_grabli_occlusion_ref.md))
## 7. Итоговое решение батла (18.12.2026, раунды 8–11) (§7 — [ref](references/prog_3d_viewer_battle_decisions_ref.md))
## 8. Итог батла (раунды 12–15, 18.12.2026, DeepSeek) — внедрено (§8 — [ref](references/prog_3d_viewer_battle_decisions_ref.md))
## 9. Повтор замера (§9 — [ref](references/prog_3d_viewer_battle_decisions_ref.md))
## 10. Разведка разнесёнок и камеры (18.12.2026, шаги 1–3, слово владельца) (§10 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 11. Разнесёнка S3D4 — live-прогон и проверка (18.12.2026, Этап 1) (§11 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 12. buildNv и стартовый ракурс — согласованный канон (19.12.2026, батл с оригиналами, раунды 1–4, слово владельца, V256) (§12 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 13. Закон 1:1 на живом прогоне нескольких сборок (19.12.2026, 4 сборки DF Держатели форм +, батл 3 раунда, слово владельца) (§13 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 14. Аффинная дельта, плечо нормализации и старт-камера (21.12.2026, V262, слово владельца, dir=PLM_S3D_EXACT_TRANSFORMS) (§14 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 15. Проекция: aspect делит экранную СТРОКУ, а не столбец модельной оси X (21.12.2026, слово владельца, dir=FIX_3D_ROTATION_STRETCH_AND_SYNC, V263) (§15 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 16. Паспорт эталонного PNG и правило имён (22.12.2026, замер по папкам каталога) (§16 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
## 17. Факт конвейера `.s3d` на 22.12.2026 (замер счётчиками) (§17 — [ref](references/prog_3d_viewer_exploded_camera_canon_ref.md))
