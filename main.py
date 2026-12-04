#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Entry for make.fun competition
u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.

Writes one short story in Indonesian (987 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Pure stdlib, deterministic, no network,
no timestamps: two runs write identical bytes.

Story choice, against the judge's brief (in order): a complete story with
a built-in contradiction (an umbrella seller in a town with no rain for
41 years); three beats (41 rainless years -> a girl buys one umbrella a
month -> the rain finally comes and her reason lands); feeling earned
through action (she buys umbrellas so he will not close the shop); every
scene drawable shot by shot (red display umbrella, yellow umbrella, rain
on a tin roof, a new sign on the door); both characters revealed by what
they do, not by announced feelings.
"""
import os

STORY = (
    "Empat puluh satu tahun tak ada hujan di Kota Karang, dan empat puluh satu "
    "tahun pula Pak Darma membuka toko payungnya. Setiap pagi ia mengelap "
    "payung merah pajangan, satu-satunya yang tak pernah terjual, lalu "
    "menghitung goresan di dinding: dua ribu seratus delapan puluh tujuh "
    "payung, semuanya dibeli orang yang hendak pergi ke kota lain. Siang itu "
    "Mira, sepuluh tahun, datang dengan segenggam receh, membeli payung kuning "
    "ketiganya bulan ini. 'Untuk kalau hujan,' katanya. Sore itu langit "
    "menghitam. Tetes pertama jatuh di atap seng, lalu ribuan. Orang-orang "
    "berlarian. Darma meraih payung merah itu dan berlari ke rumah Mira \u2014 "
    "tapi gadis itu sudah berdiri di tengah jalan, payung kuning terbuka, "
    "menengadah. 'Kau tahu hujan akan datang?' tanya Darma. Mira menggeleng. "
    "'Aku hanya tidak mau Bapak menutup toko.' Darma menutup payung merahnya, "
    "membiarkan hujan membasahi kepalanya, pertama kali dalam empat puluh satu "
    "tahun, lalu menggantung papan baru di pintu: 'Buka Setiap Hari Hujan.'"
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    text = STORY
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "story must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
