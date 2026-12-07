"""Utilitários para extrair JSON de respostas de rede e HTML, sem depender de seletores."""
from __future__ import annotations

import json
import re
from typing import Any, Callable, Iterator

_PREFIXOS = ("for (;;);", ")]}'")


def carregar_jsons(texto: str) -> list[Any]:
    """Converte um corpo de resposta em lista de objetos JSON.

    Aceita: JSON único, vários JSON separados por quebra de linha (padrão do GraphQL
    do Facebook) e o prefixo anti-hijacking "for (;;);". Linhas inválidas são ignoradas.
    """
    if not texto:
        return []
    t = texto.strip()
    for p in _PREFIXOS:
        if t.startswith(p):
            t = t[len(p):].strip()
    try:
        return [json.loads(t)]
    except (json.JSONDecodeError, ValueError):
        pass
    saida = []
    for linha in t.splitlines():
        linha = linha.strip()
        for p in _PREFIXOS:
            if linha.startswith(p):
                linha = linha[len(p):].strip()
        if not linha or linha[0] not in "[{":
            continue
        try:
            saida.append(json.loads(linha))
        except (json.JSONDecodeError, ValueError):
            continue
    return saida


def percorrer(obj: Any, condicao: Callable[[dict], bool]) -> Iterator[dict]:
    """Percorre recursivamente dicts/listas e devolve todo dict que satisfaz a condição."""
    pilha = [obj]
    while pilha:
        atual = pilha.pop()
        if isinstance(atual, dict):
            try:
                if condicao(atual):
                    yield atual
            except Exception:
                pass
            pilha.extend(atual.values())
        elif isinstance(atual, list):
            pilha.extend(atual)


_SCRIPT_JSON = re.compile(
    r"<script[^>]*type=\"application/(?:json|ld\+json)\"[^>]*>(.*?)</script>", re.S | re.I
)
_SCRIPT_ID = re.compile(
    r"<script[^>]*id=\"(?:__UNIVERSAL_DATA_FOR_REHYDRATION__|SIGI_STATE|__NEXT_DATA__)\"[^>]*>(.*?)</script>",
    re.S | re.I,
)


def jsons_do_html(html: str) -> list[Any]:
    """Extrai os blocos JSON embutidos em <script> (dados renderizados no servidor)."""
    blocos = []
    for rx in (_SCRIPT_JSON, _SCRIPT_ID):
        for m in rx.finditer(html or ""):
            conteudo = m.group(1).strip()
            if conteudo:
                blocos.extend(carregar_jsons(conteudo))
    return blocos


def como_int(v: Any) -> int:
    """Converte '1,2M', '35.4K', '1.234', 1234 em inteiro. Valores inválidos viram 0."""
    if v is None:
        return 0
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, (int, float)):
        return int(v)
    s = str(v).strip().upper().replace(" ", "")
    mult = 1
    for suf, m in (("B", 1_000_000_000), ("M", 1_000_000), ("K", 1_000), ("MIL", 1_000)):
        if s.endswith(suf):
            mult, s = m, s[: -len(suf)]
            break
    if mult > 1:
        s = s.replace(",", ".")
    else:
        s = s.replace(".", "").replace(",", "")
    try:
        return int(float(s) * mult)
    except ValueError:
        return 0
