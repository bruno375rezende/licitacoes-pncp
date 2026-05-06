from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd
import requests

from .pncp_client import PNCPClient


DATA_DIR = Path("data")


def validar_data(data: str) -> str:
    """Valida datas no formato AAAAMMDD."""
    try:
        datetime.strptime(data, "%Y%m%d")
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Data inválida: {data}. Use o formato AAAAMMDD, exemplo: 20260506."
        ) from exc
    return data


def extrair_campo(item: dict[str, Any], *nomes: str) -> Any:
    """Tenta extrair o primeiro campo existente em um dicionário."""
    for nome in nomes:
        if nome in item and item[nome] not in (None, ""):
            return item[nome]
    return ""


def normalizar_resultados(itens: list[dict[str, Any]]) -> pd.DataFrame:
    """Transforma o JSON da API em uma tabela mais amigável."""
    linhas = []

    for item in itens:
        linhas.append(
            {
                "numero_controle_pncp": extrair_campo(item, "numeroControlePNCP"),
                "orgao": extrair_campo(item, "orgaoEntidade", "orgaoEntidadeRazaoSocial"),
                "unidade": extrair_campo(item, "unidadeOrgao", "unidadeOrgaoNomeUnidade"),
                "objeto": extrair_campo(item, "objetoCompra", "objetoContratacao"),
                "modalidade": extrair_campo(item, "modalidadeNome"),
                "situacao": extrair_campo(item, "situacaoCompraNome"),
                "valor_estimado": extrair_campo(item, "valorTotalEstimado", "valorTotalHomologado"),
                "data_publicacao": extrair_campo(item, "dataPublicacaoPncp"),
                "data_abertura_proposta": extrair_campo(item, "dataAberturaProposta"),
                "link_sistema_origem": extrair_campo(item, "linkSistemaOrigem"),
            }
        )

    return pd.DataFrame(linhas)


def filtrar_por_palavra_chave(df: pd.DataFrame, palavra_chave: str | None) -> pd.DataFrame:
    """Filtra resultados pelo texto do objeto da contratação."""
    if not palavra_chave or df.empty:
        return df

    mascara = df["objeto"].astype(str).str.contains(palavra_chave, case=False, na=False)
    return df[mascara].copy()


def coletar_todas_paginas(
    client: PNCPClient,
    data_inicial: str,
    data_final: str,
    limite_paginas: int,
) -> list[dict[str, Any]]:
    """Coleta resultados da API respeitando a paginação."""
    todos_itens: list[dict[str, Any]] = []

    for pagina in range(1, limite_paginas + 1):
        retorno = client.buscar_contratacoes_publicadas(
            data_inicial=data_inicial,
            data_final=data_final,
            pagina=pagina,
        )

        itens = retorno.get("data", [])
        if not itens:
            break

        todos_itens.extend(itens)

        paginas_restantes = retorno.get("paginasRestantes", 0)
        if paginas_restantes == 0:
            break

    return todos_itens


def salvar_resultados(df: pd.DataFrame, palavra_chave: str | None) -> tuple[Path, Path]:
    DATA_DIR.mkdir(exist_ok=True)

    sufixo = palavra_chave.lower().replace(" ", "_") if palavra_chave else "geral"
    csv_path = DATA_DIR / f"licitacoes_{sufixo}.csv"
    excel_path = DATA_DIR / f"licitacoes_{sufixo}.xlsx"

    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    df.to_excel(excel_path, index=False)

    return csv_path, excel_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Coletor de licitações públicas usando a API do PNCP."
    )
    parser.add_argument("--data-inicial", required=True, type=validar_data)
    parser.add_argument("--data-final", required=True, type=validar_data)
    parser.add_argument("--palavra-chave", required=False)
    parser.add_argument("--limite-paginas", type=int, default=3)

    args = parser.parse_args()

    client = PNCPClient()

    try:
        itens = coletar_todas_paginas(
            client=client,
            data_inicial=args.data_inicial,
            data_final=args.data_final,
            limite_paginas=args.limite_paginas,
        )
    except requests.RequestException as exc:
        print(f"Erro ao consultar a API do PNCP: {exc}")
        return

    df = normalizar_resultados(itens)
    df_filtrado = filtrar_por_palavra_chave(df, args.palavra_chave)

    if df_filtrado.empty:
        print("Nenhum resultado encontrado para os filtros informados.")
        return

    csv_path, excel_path = salvar_resultados(df_filtrado, args.palavra_chave)

    print(f"Total de resultados exportados: {len(df_filtrado)}")
    print(f"CSV salvo em: {csv_path}")
    print(f"Excel salvo em: {excel_path}")


if __name__ == "__main__":
    main()
