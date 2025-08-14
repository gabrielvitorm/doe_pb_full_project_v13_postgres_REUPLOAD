#!/usr/bin/env python3
import argparse, os
from automation.doe_pb_core import DoePBScraper

def main():
    ap = argparse.ArgumentParser(description="DOE-PB Scraper (historico/diario) + Postgres")
    ap.add_argument("--modo", choices=["historico","diario"], default="diario")
    ap.add_argument("--headless", action="store_true", default=True)
    ap.add_argument("--saida", default="resultados_doe_pb.csv")
    ap.add_argument("--dir", default="downloads_doe_pb")
    ap.add_argument("--db-url", default=None, help="postgresql://user:pass@host:5432/db")
    args = ap.parse_args()

    db_url = args.db_url or os.getenv("DATABASE_URL") or os.getenv("POSTGRES_URL")

    bot = DoePBScraper(download_dir=args.dir, headless=args.headless, db_url=db_url)
    out = bot.rodar(modo=args.modo, saida_csv=args.saida)
    print(f"[OK] CSV gerado em: {out}")
    if db_url:
        print("[OK] Registros enviados ao Postgres.")

if __name__ == "__main__":
    main()
