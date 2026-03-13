#!/usr/bin/env python3
"""
Inserta 'DROP TABLE IF EXISTS `name`;' antes de cada 'CREATE TABLE `name` (' en un volcado SQL.
Uso:
  python add_drops.py input.sql output.sql
"""
import re
import sys

if len(sys.argv) < 3:
    print('Uso: python add_drops.py input.sql output.sql')
    sys.exit(1)

input_path = sys.argv[1]
output_path = sys.argv[2]

with open(input_path, 'r', encoding='utf-8') as f:
    sql = f.read()

# Regex que busca CREATE TABLE `name` (
pattern = re.compile(r"(?m)^CREATE TABLE `(.*?)`\s*\(")

def repl(m):
    name = m.group(1)
    return f"DROP TABLE IF EXISTS `{name}`;\n\nCREATE TABLE `{name}` ("

new_sql = pattern.sub(repl, sql)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(new_sql)

print(f'Archivo generado: {output_path}')
