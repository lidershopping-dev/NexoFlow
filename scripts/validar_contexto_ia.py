#!/usr/bin/env python3
"""Validação estrutural somente leitura do subconjunto usado neste kit."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

REQUIRED = (
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".windsurfrules",
    "docs/ai/PROJECT_CONTEXT.md", "docs/ai/CONTRATOS_E_EXCECOES.md",
    "docs/ai/MIGRACAO_DAS_INSTRUCOES.md", "docs/ai/COMPATIBILIDADE.md",
    "docs/ai/AUDITORIA_ESTRUTURAL.md",
    "docs/ai/CONTRATOS_OPERACIONAIS.md", "docs/ai/MATRIZ_PRESERVACAO_AGENTS.md",
    "docs/ai/HISTORICO_DAS_INSTRUCOES.md", "docs/ai/CATALOGO_COMPONENTES.md",
    ".cursor/rules/00-nexoflow-context.mdc",
    ".cursor/rules/10-business-contracts.mdc",
    ".cursor/rules/20-infrastructure.mdc",
    ".cursor/rules/30-documentation.mdc",
)
EXPECTED_IMPORTS = {"./AGENTS.md", "./docs/ai/PROJECT_CONTEXT.md"}
# Orçamentos locais de manutenção, não limites universais dos clientes.
BUDGETS = {
    "AGENTS.md": 8 * 1024,
    "CLAUDE.md": 4 * 1024,
    "GEMINI.md": 4 * 1024,
    ".windsurfrules": 4 * 1024,
    "docs/ai/PROJECT_CONTEXT.md": 16 * 1024,
}


def native_imports(content):
    """Reconhece imports isolados do kit, fora de cercas Markdown."""
    fence = None
    for line in content.splitlines():
        stripped = line.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = (token[0], len(token))
            elif token[0] == fence[0] and len(token) >= fence[1]:
                fence = None
            continue
        if fence is None:
            match = re.fullmatch(r"@(\./[^\s`]+)", stripped)
            if match:
                yield match.group(1)


def frontmatter(content):
    """Aceita apenas chave: escalar, como nos MDC distribuídos."""
    lines = content.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("frontmatter ausente ou não fechado")
    end = lines.index("---", 1)
    result = {}
    for line in lines[1:end]:
        key, separator, value = line.partition(":")
        if not separator or key.strip() in result:
            raise ValueError("campo inválido ou repetido")
        value = value.strip()
        if value in {"true", "false"}:
            parsed = value == "true"
        elif value.startswith('"'):
            parsed = json.loads(value)
        else:
            parsed = value
        result[key.strip()] = parsed
    return result


def heading_ids(text):
    ids = set()
    for heading in re.findall(r"^#{1,6} +(.+)$", text, re.MULTILINE):
        slug = re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")
        candidate = slug
        suffix = 1
        while candidate in ids:
            candidate = f"{slug}-{suffix}"
            suffix += 1
        ids.add(candidate)
    return ids


def check_links(root, texts):
    """Verifica os links locais em Markdown das instruções do kit."""
    errors = []
    for name, content in texts.items():
        if not name.endswith(".md"):
            continue
        for link in re.findall(r"\]\(([^)\s]+)\)", content):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            source = root / name
            target = (source.parent / unquote(url.path)).resolve() if url.path else source
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{name}: destino local inválido: {link}")
            elif url.fragment and target.suffix == ".md":
                anchors = heading_ids(target.read_text(encoding="utf-8"))
                if unquote(url.fragment) not in anchors:
                    errors.append(f"{name}: seção não encontrada: {link}")
    return sorted(set(errors))


ORIGEM = "569c51ff4a7403770b8d3a003c16b5a07157b162"
# Índice das 147 linhas com conteúdo em ORIGEM:AGENTS.md. Funciona em clone raso.
LINHAS_ORIGINAIS = {
    *range(1, 192, 2),
    *range(193, 202),
    203, 205, 208,
    *range(211, 220),
    *range(221, 238, 2),
    238, 239, 241, 243,
    *range(244, 259, 2),
    259, 260, 261, 263, 265, 266, 267, 269, 271,
}


def conferir_matriz(texto):
    """Confere rastreabilidade, sem inferir equivalência semântica dos contratos."""
    vistos = set()
    erros = []
    prefixo = f"https://github.com/felipetelesbarbosa/NexoFlow/blob/{ORIGEM}/AGENTS.md"
    for linha in texto.splitlines():
        if not linha.startswith("| [L"):
            continue
        match = re.match(r"^\| \[(L(\d+)(?:-L(\d+))?)\]\(([^)]+)\) \| ", linha)
        if not match or match[4] != f"{prefixo}#{match[1]}":
            erros.append("matriz: origem ou âncora inválida")
            continue
        inicio, fim = int(match[2]), int(match[3] or match[2])
        if inicio not in LINHAS_ORIGINAIS or fim not in LINHAS_ORIGINAIS or fim < inicio:
            erros.append(f"matriz: intervalo inválido {match[1]}")
            continue
        trecho = set(range(inicio, fim + 1)) & LINHAS_ORIGINAIS
        if trecho & vistos:
            erros.append(f"matriz: sobreposição em {match[1]}")
        if not re.search(r"\| \[Abrir\]\([^)]+\) \| [^|]+ \|$", linha):
            erros.append(f"matriz: destino ou justificativa ausente em {match[1]}")
        vistos.update(trecho)
    if faltam := LINHAS_ORIGINAIS - vistos:
        erros.append(f"matriz: cobertura incompleta nas linhas {sorted(faltam)}")
    return erros


def validate(root):
    root = root.resolve()
    errors, warnings, texts, sizes = [], [], {}, {}
    for name in REQUIRED:
        path = root / name
        try:
            data = path.read_bytes()
            texts[name] = data.decode("utf-8")
            sizes[name] = len(data)
        except (OSError, UnicodeError) as exc:
            errors.append(f"{name}: não foi possível ler UTF-8 ({type(exc).__name__})")
    for name, budget in BUDGETS.items():
        if sizes.get(name, 0) > budget:
            errors.append(f"{name}: excede orçamento local de {budget} bytes")

    def visit(path, stack, depth, maximum):
        if path in stack:
            errors.append("ciclo de imports: " + " -> ".join(p.name for p in (*stack, path)))
            return
        if depth > maximum:
            errors.append(f"{path.name}: profundidade de import excede {maximum}")
            return
        try:
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append(f"{path.name}: import ausente ou ilegível")
            return
        for relative in native_imports(content):
            target = (path.parent / relative).resolve()
            if not target.is_relative_to(root):
                errors.append(f"{path.name}: import fora do pacote")
                continue
            visit(target, (*stack, path), depth + 1, maximum)

    for name, depth in (("CLAUDE.md", 4), ("GEMINI.md", 5)):
        if name not in texts:
            continue
        imports = list(native_imports(texts[name]))
        if set(imports) != EXPECTED_IMPORTS or len(imports) != 2:
            errors.append(f"{name}: imports esperados ausentes ou duplicados")
        visit(root / name, (), 0, depth)

    for name, content in texts.items():
        if not name.endswith(".mdc"):
            continue
        try:
            fields = frontmatter(content)
            if not isinstance(fields.get("alwaysApply"), bool):
                raise ValueError("alwaysApply deve ser booleano")
            if not isinstance(fields.get("description"), str) or not fields["description"].strip():
                raise ValueError("description deve ser texto não vazio")
            if name.endswith("00-nexoflow-context.mdc"):
                if fields["alwaysApply"] is not True or fields.get("globs"):
                    raise ValueError("entrada comum precisa ser sempre ativa e sem globs")
            else:
                patterns = fields.get("globs")
                if fields["alwaysApply"] is not False or not isinstance(patterns, str):
                    raise ValueError("regra especializada exige globs e alwaysApply false")
                if any(not pattern.strip() for pattern in patterns.split(",")):
                    raise ValueError("glob vazio")
            if sizes[name] > 3 * 1024:
                raise ValueError("regra excede orçamento local de 3072 bytes")
        except (ValueError, TypeError) as exc:
            errors.append(f"{name}: {exc}")

    errors.extend(check_links(root, texts))
    errors.extend(conferir_matriz(texts.get("docs/ai/MATRIZ_PRESERVACAO_AGENTS.md", "")))

    warnings.extend([
        "Não verifica configurações globais, overrides, confiança ou leitura real dos clientes.",
        "Não verifica equivalência dos contratos antigos nem instalação no GitHub/VPS.",
        "Não verifica todos os formatos YAML/imports; cobre o subconjunto adotado pelo kit.",
    ])
    return {
        "estado": "APROVADO_ESTRUTURAL" if not errors else "REPROVADO_ESTRUTURAL",
        "arquivos_obrigatorios": len(REQUIRED),
        "tamanhos_bytes": sizes,
        "erros": errors,
        "limites": warnings,
        "carregamento_real_clientes": "PENDENTE",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raiz", type=Path, default=Path(__file__).resolve().parents[1])
    result = validate(parser.parse_args().raiz)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if result["erros"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
