import asyncio
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SCADA Nuclear Simulator Engine")

# 1. Dicionário de Variáveis (O Estado Físico do Reator)


class ReactorState(BaseModel):
    status: str = "OPERACIONAL"
    core_temp: float = 310.0      # Temperatura do núcleo (ºC)
    pressure: float = 15.5        # Pressão do sistema (MPa)
    coolant_flow: float = 100.0   # Fluxo de água das bombas (%)
    control_rods: float = 0.0     # Barras de controle absorvedoras (%)


# Cria a instância da nossa usina
reactor = ReactorState()

# 2. O Motor Físico (Loop Contínuo da Termodinâmica)


# 2. O Motor Físico (Loop Contínuo da Termodinâmica)
# 2. O Motor Físico (Loop Contínuo da Termodinâmica)
async def physics_loop():
    while True:
        if reactor.status != "COLAPSO TOTAL (MELTDOWN)":

            # FASE A: Processamento Matemático
            if reactor.control_rods == 100.0:
                # DEFESA: Reação interrompida. Queda drástica de calor.
                reactor.core_temp = max(50.0, reactor.core_temp - 30.0)
                reactor.pressure = max(1.0, reactor.pressure - 2.0)
            elif reactor.coolant_flow < 50.0:
                # ATAQUE: Sem resfriamento. Calor sobe exponencialmente.
                reactor.core_temp += 15.5
                reactor.pressure += 1.2
            else:
                # ESTADO NOMINAL
                if reactor.core_temp > 310.0:
                    reactor.core_temp -= 5.0
                    reactor.pressure -= 0.5

            # FASE B: Avaliação do Sistema de Segurança (SIEM / HMI)
            if reactor.core_temp >= 1000.0:
                reactor.status = "COLAPSO TOTAL (MELTDOWN)"
                reactor.coolant_flow = 0.0
            elif reactor.core_temp >= 400.0:
                reactor.status = "CRITICO - RISCO DE FUSAO"
            elif reactor.control_rods == 100.0 and reactor.core_temp < 300.0:
                reactor.status = "DESLIGADO EM SEGURANCA"
            else:
                reactor.status = "OPERACIONAL"

        await asyncio.sleep(1)
# 3. Ignição: Liga a simulação quando o servidor sobe


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(physics_loop())

# 4. A Ponte de Rede: Onde a Interface e o SIEM vão ler os dados


@app.get("/telemetry")
def get_telemetry():
    return reactor
# 5. Vetor de Ataque (Simulação de Invasão SCADA)


@app.post("/sabotage")
def sabotage_pumps():
    # O ataque zera o fluxo de água instantaneamente
    reactor.coolant_flow = 0.0
    return {"alerta": "CRÍTICO: Injeção de comando detectada. Bombas desativadas!"}
# 6. Mecanismo de Defesa (Botão SCRAM)


@app.post("/scram")
def trigger_scram():
    # Verifica se ainda dá tempo de salvar
    if reactor.status == "COLAPSO TOTAL (MELTDOWN)":
        return {"alerta": "FALHA: Tarde demais. Estrutura do reator já foi derretida."}

    # Insere as barras em 100%
    reactor.control_rods = 100.0
    return {"alerta": "DEFESA ATIVA: Barras inseridas. Reação em cadeia abortada."}
