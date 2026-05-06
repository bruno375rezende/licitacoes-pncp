from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass
class PNCPClient:
    """Cliente simples para consultas públicas no PNCP."""

    base_url: str = "https://pncp.gov.br/api/consulta"
    timeout: int = 30

    def buscar_contratacoes_publicadas(
        self,
        data_inicial: str,
        data_final: str,
        pagina: int = 1,
        tamanho_pagina: int = 50,
    ) -> dict[str, Any]:
        """
        Busca contratações publicadas no PNCP em um período.

        Datas devem estar no formato AAAAMMDD, exemplo: 20260506.
        """
        endpoint = f"{self.base_url}/v1/contratacoes/publicacao"
        params = {
            "dataInicial": data_inicial,
            "dataFinal": data_final,
            "pagina": pagina,
            "tamanhoPagina": tamanho_pagina,
        }

        response = requests.get(endpoint, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()
