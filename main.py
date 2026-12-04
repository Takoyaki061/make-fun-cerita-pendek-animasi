#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — entry program.

Writes one short story (max 1000 characters) to /output/entry.txt.
Deterministic, stdlib only, no network, no files read.
"""

import os

STORY = (
    "Subuh di Jalan Kembang, Pak Yusuf menabur tepung di papan kayu. "
    "Roda gerobaknya berdecit tiga nada \u2014 ci, mi, sol \u2014 seperti biasa.\n\n"
    "Pagi ini nadanya lain: lagu Jawa lama tentang bulan yang pulang, "
    "lagu yang dulu dihunus istrinya sambil mengulen adonan. Sudah tiga "
    "tahun sejak istrinya pergi, dan roda itu tak pernah bernyanyi lain.\n\n"
    "Pak Yusuf meletakkan sutil. Gerobak bergerak sendiri, pelan, ke utara. "
    "Ia mengikutinya, tangan masih lengket tepung. Lewat pasar, tukang "
    "parkir, gang sempit berbau kenanga. Gerobak berhenti di depan "
    "pekarangan kosong, di bawah pohon sawo \u2014 tempat istrinya dulu "
    "berjualan dawet, sebelum kaki kirinya sakit.\n\n"
    "Ia mengeluarkan mangkuk, mengisi air, meletakkannya di atas gerobak. "
    "\u201cSudah,\u201d katanya. \u201cKita buka di sini saja.\u201d\n\n"
    "Lalu ia menyalakan arang. Asap naik. Roda itu berhenti berdecit."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, "story must be 1-1000 characters"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what the scorer will see: valid UTF-8,
    # 1-1000 characters, not only whitespace, byte-identical.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written output differs from the story"
    assert written.strip(), "story must not be only whitespace"


if __name__ == "__main__":
    main()
