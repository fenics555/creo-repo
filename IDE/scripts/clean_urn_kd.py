import os
import shutil
import sys

BASE = r"D:\AI\log\urn\cline"
ARCH = r"D:\AI\log\reports\kd_translate_archive"
REP = r"D:\AI\log\reports"
KD = os.path.join(BASE, "kd_translate")

MOVES_KD = ["undo_rename.csv", "trans_all.tsv", "RENAME_MAP_DRYRUN.csv",
            "RENAME_TAIL_DRYRUN.csv", "PLAN_TRANSLATE_Y.md",
            "src_\u8bf4\u660e_RUS.txt"]
MOVES_TOP = ["estafeta_s21.md", "PLAN_LLM_ROUTER.md", "CLEANUP_AUDIT_DAI.md",
             "clean_cline_20d_report.txt", "AUDIT_PLM_READER.md"]

def kd_keep(name):
    return name in MOVES_KD or name.startswith("recon_")

def kd_candidates():
    out = []
    for root, dirs, files in os.walk(KD):
        for f in files:
            if not kd_keep(f):
                out.append(os.path.join(root, f))
    return out

def top_candidates():
    return [os.path.join(BASE, f) for f in os.listdir(BASE)
            if os.path.isfile(os.path.join(BASE, f)) and f not in MOVES_TOP
            and f not in ("loop_watch.lock", "loop_watch_stats.json")]


def subdirs():
    # git_backup_tools skipped: hidden .git backup, needs separate word
    return [os.path.join(BASE, d) for d in
            ("bench_plm", "cline_state_backup", "__pycache__")
            if os.path.isdir(os.path.join(BASE, d))]

def main(dry):
    if not dry:
        os.makedirs(ARCH, exist_ok=True)
        os.makedirs(REP, exist_ok=True)
    cand_kd = kd_candidates()
    cand_top = top_candidates()
    sub = subdirs()
    sub_files = []
    for d in sub:
        for root, dirs, files in os.walk(d):
            for f in files:
                if f not in MOVES_TOP:
                    sub_files.append(os.path.join(root, f))
    allc = cand_kd + cand_top + sub_files
    total = sum(os.path.getsize(p) for p in allc)
    print("candidates: files=%d bytes=%d" % (len(allc), total))
    if dry:
        return
    for name in MOVES_KD:
        src = os.path.join(KD, name)
        if os.path.isfile(src):
            shutil.move(src, os.path.join(ARCH, name))
    for p in os.listdir(KD):
        if p.startswith("recon_"):
            shutil.move(os.path.join(KD, p), os.path.join(ARCH, p))
    for name in MOVES_TOP:
        for root, dirs, files in os.walk(BASE):
            if name in files:
                shutil.move(os.path.join(root, name), os.path.join(REP, name))
                break
    freed = 0
    for p in allc:
        if os.path.isfile(p):
            freed += os.path.getsize(p)
            os.remove(p)
    for d in [KD] + sub:
        if os.path.isdir(d) and not os.listdir(d):
            os.rmdir(d)
            print("rmdir: %s" % d)
    print("freed bytes=%d MB=%.1f" % (freed, freed / 1048576.0))

if __name__ == "__main__":
    dry = len(sys.argv) > 1 and sys.argv[1] == "dry"
    main(dry)
