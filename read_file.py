"""18.11.2026"""

from argparse import ArgumentParser
from time import perf_counter as pc

from rich.console import Console

p = ArgumentParser()
p.add_argument("files", nargs="+", type=str)
files = p.parse_args().files
more = len(files) > 1

c = Console()
RENK = "gold3"
BASLANGIC = pc()

for file in files:
    try:
        if more:
            c.print(f"\n[bold {RENK}]========= {file} =========")
        with open(file, "r", encoding="utf-8") as f:
            print(f.read())
        if more:
            c.print(f"[bold {RENK}]=========={'='*len(file)}==========")
    except FileNotFoundError:
        c.print(f'\n[red3]- [bold]"{file}"[/] Adında bir  dosya bulunamadı.')

c.print(f"[dark_sea_green4]+ İşlemler {pc()-BASLANGIC:.3f} saniye içinde tamamlandı.")
