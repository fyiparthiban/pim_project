#!/usr/bin/env python3
"""
infoman.py - Personal Information Manager (PIM)
Usage:
  Interactive:        python infoman.py
  Add via CLI:        python infoman.py --name "Alice" --age 25 --city "Mumbai" --hobbies "reading,coding" --save
  List saved entries: python infoman.py --list
"""
from pathlib import Path
import json
import argparse
from typing import List, Dict, Optional

DATA_FILE = Path("data/pim.json")

def normalize_hobbies(h_raw: Optional[str] = None) -> List[str]:
    if not h_raw:
        return []
    return [x.strip() for x in h_raw.split(",") if x.strip()]

def save_person(person: Dict, path: Path = DATA_FILE) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = []
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf8"))
            if not isinstance(data, list):
                data = []
        except Exception:
            data = []
    data.append(person)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8")
    return path

def load_all(path: Path = DATA_FILE):
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []

def format_person(person: Dict) -> str:
    name = person.get("name","")
    age = person.get("age","")
    city = person.get("city","")
    hobbies = ", ".join(person.get("hobbies",[]) or []) or "None"
    width = 46
    inner = width - 2
    line = "-" * width
    header = f"| {'PERSONAL INFORMATION MANAGER':^{inner}} |"
    def wrap(text, n):
        return [text[i:i+n] for i in range(0, len(text), n)] or [""]
    hobby_lines = wrap(hobbies, inner - len("Hobbies: ") - 1)
    out = [line, header, line]
    out.append(f"| Name: {name:<{inner - len('Name: ')}} |")
    out.append(f"| Age: {str(age):<{inner - len('Age: ')}} |")
    out.append(f"| City: {city:<{inner - len('City: ')}} |")
    out.append(f"| Hobbies: {hobby_lines[0]:<{inner - len('Hobbies: ')}} |")
    for extra in hobby_lines[1:]:
        out.append(f"| {'':9}{extra:<{inner - 9}} |")
    out.append(line)
    return "\n".join(out)

def interactive_collect() -> Dict:
    name = input("Enter your full name: ").strip()
    while not name:
        name = input("Name cannot be empty. Enter your full name: ").strip()
    while True:
        raw = input("Enter your age (years): ").strip()
        if raw == "":
            age = None
            break
        try:
            age = int(raw)
            if age < 0:
                print("Age cannot be negative."); continue
            break
        except ValueError:
            print("Please enter a valid non-negative integer for age.")
    city = input("Enter your city: ").strip()
    hobbies_raw = input("Enter your hobbies (comma-separated): ").strip()
    hobbies = normalize_hobbies(hobbies_raw)
    return {"name": name, "age": age, "city": city, "hobbies": hobbies}

def parse_args():
    p = argparse.ArgumentParser(description="Personal Information Manager (PIM)")
    p.add_argument("--name", help="Full name")
    p.add_argument("--age", help="Age in years", type=int)
    p.add_argument("--city", help="City")
    p.add_argument("--hobbies", help="Comma-separated hobbies")
    p.add_argument("--save", action="store_true", help="Save this entry to disk")
    p.add_argument("--list", action="store_true", help="List saved entries")
    return p.parse_args()

def main():
    args = parse_args()
    if args.list:
        all_people = load_all()
        if not all_people:
            print("No saved entries found.")
            return
        for idx, p in enumerate(all_people, start=1):
            print(f"\nSaved entry #{idx}:")
            print(format_person(p))
        return
    if args.name or args.age is not None or args.city or args.hobbies:
        person = {
            "name": args.name or "",
            "age": args.age,
            "city": args.city or "",
            "hobbies": normalize_hobbies(args.hobbies)
        }
    else:
        person = interactive_collect()
    print("\n" + format_person(person) + "\n")
    if args.save:
        saved_path = save_person(person)
        print(f"Saved entry to: {saved_path}")

if __name__ == "__main__":
    main()
