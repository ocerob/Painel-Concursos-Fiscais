def main():
    # ATUALIZAÇÃO AUTOMÁTICA DESATIVADA
    if os.environ.get("ATUALIZACAO_ATIVA", "false").lower() != "true":
        print("Atualização automática desativada. dados.json preservado.")
        return

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Erro: GEMINI_API_KEY não configurada.")

    # restante do código permanece igual
