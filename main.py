#!/usr/bin/env python3
"""Write the short-story entry for the make.fun animation bounty."""

import os
from pathlib import Path

ENTRY = """Benang Terakhir

Mbah Rukmi, 78 tahun, pembuat layangan terakhir di kampung yang lautnya surut tiga musim. Perahu miring di lumpur retak. Telinganya makin tuli; ia ingin mendengar ombak sekali lagi.

Senja itu ia menyeret pari merah sebesar pintu, rambut peraknya dikepang benang. Tak ada angin. Ia berlari pincang melewati perahu karam, menarik, berlari lagi. Pari itu naik menembus awan; benangnya tersangkut di tepi langit.

Ia menarik. Langit berkerut seperti kain basah. Laut di cakrawala terangkat, menggantung di udara, ikan perak meluncur di lipatannya.

Benang melukai telapaknya. Menarik terus merobek langit; melepas kehilangan pari terakhir buatannya. Ia menatapnya lama, lalu menggigit benang.

Pari merah berputar, siripnya mengepak sungguhan. Langit jatuh jadi hujan. Lumpur berubah laut, perahu terangkat, ombak menghantam tiang rumah.

Di perahu yang bergoyang, Mbah Rukmi tertawa mendengar ombak. Di air jernih, pari merah berenang menjauh, mengepak sekali—seperti melambai."""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
