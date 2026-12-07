"""Classificação opcional com Claude (USAR_LLM=true).

Envia copy + trecho da landing page e recebe JSON validado por schema
(structured outputs). Falhas de autenticação, rede ou recusa não quebram o pipeline:
o item simplesmente fica sem score_llm.

Autenticação: `ant auth login` (recomendado) ou a variável ANTHROPIC_API_KEY.
"""
from __future__ import annotations

import json
import logging

from .classificador import combinar_llm
from .config import Config
from .modelos import ProdutoAvaliado

log = logging.getLogger(__name__)

SCHEMA = {
    "type": "object",
    "properties": {
        "produto": {"type": "string", "description": "Nome curto e genérico do produto anunciado"},
        "estoque_brasil": {"type": "integer", "description": "0 a 10: evidência de envio a partir do Brasil"},
        "apelo_natal": {"type": "integer", "description": "0 a 10: força como presente de Natal"},
        "potencial_dropshipping": {"type": "integer", "description": "0 a 10: margem, demonstrabilidade em vídeo, baixa complexidade"},
        "justificativa": {"type": "string", "description": "Uma frase em português"},
    },
    "required": ["produto", "estoque_brasil", "apelo_natal", "potencial_dropshipping", "justificativa"],
    "additionalProperties": False,
}

SISTEMA = (
    "Você avalia anúncios do e-commerce brasileiro para quem faz dropshipping nacional no Natal. "
    "Seja cético: só dê nota alta de estoque_brasil com evidência explícita (Full, Correios, Sedex, "
    "pronta entrega, envio de SP, sem taxas). Prazos de 15 a 40 dias ou origem China = nota baixa. "
    "potencial_dropshipping considera ticket de R$60 a R$200, margem, se o produto se demonstra em "
    "vídeo curto e se não exige tamanho, variação complexa ou certificação."
)


def _prompt(p: ProdutoAvaliado) -> str:
    a = p.anuncio
    return (
        f"Página: {a.pagina}\nTítulo: {a.titulo}\nCopy do anúncio:\n{a.copy[:1500]}\n\n"
        f"Link: {a.link_destino}\nDias no ar: {a.dias_ativo}\n"
        f"Anúncios com o mesmo criativo: {a.anuncios_semelhantes}\n\n"
        f"Trecho da landing page:\n{p.texto_landing[:2500] or '(não lida)'}"
    )


def classificar(itens: list[ProdutoAvaliado], cfg: Config) -> None:
    """Preenche score_llm/produto_llm nos N primeiros itens (in-place)."""
    try:
        import anthropic
    except ImportError:
        log.warning("Pacote 'anthropic' não instalado: pulando o LLM")
        return

    try:
        cliente = anthropic.Anthropic()
    except Exception as e:
        log.warning("LLM indisponível (%s). Rode `ant auth login` ou defina ANTHROPIC_API_KEY.", e)
        return

    alvo = itens[: cfg.llm_max_itens]
    log.info("Classificando %d itens com %s...", len(alvo), cfg.llm_modelo)
    for i, p in enumerate(alvo, 1):
        try:
            resp = cliente.beta.messages.create(
                model=cfg.llm_modelo,
                max_tokens=2000,
                system=SISTEMA,
                messages=[{"role": "user", "content": _prompt(p)}],
                output_config={
                    "effort": "low",
                    "format": {"type": "json_schema", "schema": SCHEMA},
                },
                # se o modelo recusar por política, a API tenta outro modelo automaticamente
                betas=["server-side-fallback-2026-07-01"],
                fallbacks="default",
            )
            if resp.stop_reason == "refusal":
                log.debug("Item %d recusado pelo modelo", i)
                continue
            texto = next((b.text for b in resp.content if b.type == "text"), "")
            dados = json.loads(texto)
            notas = [dados["estoque_brasil"], dados["apelo_natal"], dados["potencial_dropshipping"]]
            p.score_llm = round(sum(max(0, min(10, int(n))) for n in notas) / 30 * 100, 1)
            p.produto_llm = str(dados.get("produto", ""))[:80]
            p.justificativa_llm = str(dados.get("justificativa", ""))[:300]
            combinar_llm(p)
        except TypeError as e:  # o SDK lança TypeError quando não acha nenhuma credencial
            if "authentication" in str(e).lower():
                log.warning("LLM sem credencial. Rode `ant auth login` ou defina ANTHROPIC_API_KEY.")
                return
            log.debug("Erro no item %d: %s", i, e)
        except anthropic.AuthenticationError:
            log.warning("Falha de autenticação no LLM. Rode `ant auth login` ou defina ANTHROPIC_API_KEY.")
            return
        except anthropic.RateLimitError:
            log.warning("Limite de requisições do LLM atingido; parando no item %d", i)
            return
        except anthropic.APIStatusError as e:
            log.warning("Erro da API no item %d: %s", i, e.status_code)
        except anthropic.APIConnectionError:
            log.warning("Sem conexão com a API do LLM; parando")
            return
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            log.debug("Resposta inválida no item %d: %s", i, e)
    itens.sort(key=lambda x: x.score_validacao, reverse=True)
