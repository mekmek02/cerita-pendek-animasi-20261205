#!/usr/bin/env python3
"""Write the short-story entry for the make.fun animation bounty."""

import os
from pathlib import Path

ENTRY = """Benang Terakhir

Mbah Rukmi, pembuat layangan terakhir di kampung yang lautnya surut tiga musim. Perahu miring di lumpur retak, jaring kering di tiang. Tiap pagi kerang di telinga tulinya hanya mendesis. Ia ingin mendengar ombak sekali lagi.

Senja itu ia menyeret pari merah sebesar pintu, kepang peraknya terikat benang. Tanpa angin, ia berlari pincang melewati perahu karam, menarik, berlari lagi. Pari naik menembus awan; benangnya tersangkut di tepi langit.

Ia menarik. Langit berkerut seperti kain basah. Laut terangkat menggantung; ikan perak meluncur di lipatannya.

Benang melukai telapaknya. Menarik terus merobek langit; melepas kehilangan pari terakhirnya. Ia menatap lama, lalu menggigit benang.

Pari berputar, siripnya mengepak sungguhan. Langit jatuh jadi hujan. Lumpur jadi laut, perahu terangkat, ombak menghantam tiang rumah.

Di perahu bergoyang, Mbah Rukmi tertawa: ombak terdengar jelas, bukan desis kerang. Pari merah berenang menjauh, mengepak sekali—seperti melambai."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
