#!/usr/bin/env python3
"""Catatan paling sopan setelah production terhapus tak sengaja."""

import os
import sys
from pathlib import Path

BATAS_BAWAH = 1
BATAS_ATAS = 200
NAMA_BERKAS = "entry.txt"

# Revisi 1: kesopanan dibuat spesifik -- teh, biskuit di dekat backup,
# dan menawarkan bantuan kecil yang sopan saat restore berjalan.
PESAN = (
    "Good morning, and please forgive me: I seem to have deleted "
    "production. I have put the kettle on, left biscuits by the "
    "backups, and will hold the door while you restore it."
)


def periksa_pesan(teks):
    """Pastikan pesan tepat satu baris dan berada dalam batas gate."""
    if not isinstance(teks, str):
        raise TypeError("pesan harus berupa teks")
    bersih = teks.strip()
    if "\n" in bersih or "\r" in bersih:
        raise ValueError("pesan harus tepat satu baris")
    if len(bersih) < BATAS_BAWAH:
        raise ValueError("pesan tidak boleh kosong")
    if len(bersih) > BATAS_ATAS:
        raise ValueError("pesan melewati 200 karakter")
    if "  " in bersih or "\t" in bersih:
        raise ValueError("spasi ganda dan tab tidak diperbolehkan")
    # Revisi 2: kunci nada catatan -- harus benar-benar meminta maaf,
    # menyebut bencana apa adanya, dan ditutup rapi seperti surat kecil.
    huruf_kecil = bersih.lower()
    if "forgive me" not in huruf_kecil:
        raise ValueError("catatan harus meminta maaf secara eksplisit")
    if "deleted production" not in huruf_kecil:
        raise ValueError("catatan harus mengakui penghapusan production")
    if not bersih[0].isupper():
        raise ValueError("catatan sopan diawali huruf kapital")
    if not bersih.endswith("."):
        raise ValueError("catatan sopan diakhiri titik")
    return bersih


def pilih_direktori_keluaran():
    """Hormati MAKEFUN_OUTPUT_DIR, lalu /output, lalu folder kerja."""
    dari_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if dari_env:
        tujuan = Path(dari_env).expanduser()
        tujuan.mkdir(parents=True, exist_ok=True)
        return tujuan
    folder_output = Path("/output")
    if folder_output.is_dir() and os.access(folder_output, os.W_OK):
        return folder_output
    return Path.cwd()


def tulis_entri(pesan):
    """Tulis pesan tervalidasi ke entry.txt dan verifikasi isinya."""
    folder = pilih_direktori_keluaran()
    jalur = folder / NAMA_BERKAS
    jalur.write_text(pesan + "\n", encoding="utf-8")
    terbaca = jalur.read_text(encoding="utf-8").strip()
    if terbaca != pesan:
        raise OSError("isi entry.txt tidak sama dengan pesan")
    return jalur


def main():
    try:
        pesan_final = periksa_pesan(PESAN)
        tulis_entri(pesan_final)
    except (TypeError, ValueError, OSError) as galat:
        print(f"gagal: {galat}", file=sys.stderr)
        return 1
    print(pesan_final)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
