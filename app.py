import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import calendar
import json
from io import BytesIO
from sklearn.linear_model import LinearRegression

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================
st.set_page_config(
    page_title="FinanceFlow Pro | Assistente Financeiro IA",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# ESTILO CUSTOMIZADO PREMIUM
# =========================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    
    :root {
        --primary: #7C3AED;
        --primary-light: #A78BFA;
        --success: #10B981;
        --warning: #F59E0B;
        --danger: #EF4444;
        --info: #3B82F6;
        --bg-dark: #0F172A;
        --card-bg: #1E293B;
        --border-color: #334155;
    }

    .stApp {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        font-family: 'Inter', sans-serif;
    }

    .premium-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.9) 0%, rgba(15, 23, 42, 0.95) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(124, 58, 237, 0.2);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .premium-card:hover {
        transform: translateY(-4px);
        border-color: var(--primary);
        box-shadow: 0 12px 48px rgba(124, 58, 237, 0.2);
    }

    .metric-value-large {
        font-size: 48px;
        font-weight: 800;
        background: linear-gradient(135deg, #F8FAFC 0%, #E2E8F0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.2;
    }

    .metric-label-premium {
        color: #94A3B8;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .insight-card {
        background: linear-gradient(135deg, #7C3AED 0%, #A78BFA 100%);
        border-radius: 16px;
        padding: 20px;
        color: white;
        position: relative;
        overflow: hidden;
    }

    .alert-premium {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
        border-left: 4px solid var(--danger);
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
    }
    
    .alert-success {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
        border-left: 4px solid var(--success);
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
    }
    
    .alert-warning {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.1) 0%, rgba(245, 158, 11, 0.05) 100%);
        border-left: 4px solid var(--warning);
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
    }

    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s;
        box-shadow: 0 4px 12px rgba(124, 58, 237, 0.3);
    }
    
    .stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617 0%, #0F172A 100%);
        border-right: 1px solid rgba(124, 58, 237, 0.2);
    }

    .stProgress > div > div {
        background: linear-gradient(90deg, var(--primary) 0%, var(--primary-light) 100%);
        border-radius: 10px;
    }

    .mode-card {
        position: relative;
        padding: 24px;
        border-radius: 20px;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .mode-poor {
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%);
    }
    
    .mode-rich {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
    }

    .achievement-card {
        background: linear-gradient(135deg, #F59E0B 0%, #D97706 100%);
        border-radius: 16px;
        padding: 16px;
        color: white;
        text-align: center;
    }
    
    .level-badge {
        background: linear-gradient(135deg, #7C3AED 0%, #A78BFA 100%);
        border-radius: 50px;
        padding: 8px 16px;
        display: inline-block;
        font-weight: 700;
        color: white;
    }

    .transaction-card {
        background: var(--card-bg);
        border-radius: 12px;
        padding: 15px;
        margin: 10px 0;
        border-left: 4px solid var(--primary);
        transition: all 0.3s;
    }
    
    .transaction-card:hover {
        background: #2D3748;
        transform: translateX(5px);
    }

    .floating-add-btn {
        position: fixed;
        bottom: 30px;
        right: 30px;
        width: 60px;
        height: 60px;
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 30px;
        box-shadow: 0 8px 24px rgba(124, 58, 237, 0.4);
        cursor: pointer;
        z-index: 999;
        transition: all 0.3s;
    }
    
    .floating-add-btn:hover {
        transform: scale(1.1);
        box-shadow: 0 12px 32px rgba(124, 58, 237, 0.6);
    }

    .animate-in {
        animation: slideIn 0.5s ease-out;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
</style>
""", unsafe_allow_html=True)

# =========================
# INICIALIZAÇÃO DE DADOS
# =========================
def initialize_data():
    """Inicializa todos os dados do sistema"""
    
    # Gamificação
    if 'user_level' not in st.session_state:
        st.session_state.user_level = 1
    if 'user_xp' not in st.session_state:
        st.session_state.user_xp = 0
    if 'achievements' not in st.session_state:
        st.session_state.achievements = []
    if 'streak_days' not in st.session_state:
        st.session_state.streak_days = 0
    if 'last_login' not in st.session_state:
        st.session_state.last_login = datetime.now().date()
    
    # Transações
    if 'transactions' not in st.session_state:
        today = datetime.now()
        transactions_data = []
        
        # Gastos fixos
        fixed_expenses = [
            {"desc": "Aluguel", "amount": -2000, "category": "Moradia", "day": 5},
            {"desc": "Internet", "amount": -120, "category": "Moradia", "day": 10},
            {"desc": "Netflix", "amount": -45, "category": "Lazer", "day": 15},
            {"desc": "Academia", "amount": -110, "category": "Saúde", "day": 1},
            {"desc": "Plano de Saúde", "amount": -350, "category": "Saúde", "day": 20},
        ]
        
        for expense in fixed_expenses:
            date = today.replace(day=min(expense['day'], 28))
            if date > today:
                date = date.replace(month=today.month-1 if today.month > 1 else 12)
            
            transactions_data.append({
                "Data": date,
                "Descrição": expense['desc'],
                "Valor": expense['amount'],
                "Categoria": expense['category'],
                "Tipo": "Fixo",
                "Método": "Débito Automático",
                "Banco": "Itaú",
                "Pago": True
            })
        
        # Transações variáveis
        variable_transactions = [
            {"desc": "Salário", "amount": 5000, "category": "Receita", "type": "Pix Recebido", "days_ago": 25, "bank": "Itaú"},
            {"desc": "Freelance", "amount": 800, "category": "Receita", "type": "Pix Recebido", "days_ago": 10, "bank": "Nubank"},
            {"desc": "Mercado", "amount": -450, "category": "Alimentação", "type": "Compra", "days_ago": 3, "bank": "Nubank"},
            {"desc": "Uber", "amount": -35, "category": "Transporte", "type": "Compra", "days_ago": 2, "bank": "Inter"},
            {"desc": "iFood", "amount": -65, "category": "Alimentação", "type": "Compra", "days_ago": 1, "bank": "Nubank"},
            {"desc": "Farmácia", "amount": -85, "category": "Saúde", "type": "Compra", "days_ago": 5, "bank": "Itaú"},
            {"desc": "Restaurante", "amount": -120, "category": "Alimentação", "type": "Compra", "days_ago": 7, "bank": "Inter"},
            {"desc": "Cinema", "amount": -60, "category": "Lazer", "type": "Compra", "days_ago": 8, "bank": "Nubank"},
        ]
        
        for trans in variable_transactions:
            transactions_data.append({
                "Data": today - timedelta(days=trans['days_ago']),
                "Descrição": trans['desc'],
                "Valor": trans['amount'],
                "Categoria": trans['category'],
                "Tipo": "Variável",
                "Método": trans['type'],
                "Banco": trans['bank'],
                "Pago": True
            })
        
        st.session_state.transactions = pd.DataFrame(transactions_data)
        st.session_state.transactions['Data'] = pd.to_datetime(st.session_state.transactions['Data'])
    
    # Bancos
    if 'banks' not in st.session_state:
        st.session_state.banks = {
            "Nubank": {"saldo": 2450.00, "cor": "#8A05BE", "icon": "💜", "limite": 5000.00},
            "Itaú": {"saldo": 12800.50, "cor": "#EC7000", "icon": "🧡", "limite": 10000.00},
            "Inter": {"saldo": 450.20, "cor": "#FF7A00", "icon": "🟠", "limite": 2000.00},
            "Carteira": {"saldo": 200.00, "cor": "#10B981", "icon": "👛", "limite": 0},
        }
    
    # Cartões de Crédito
    if 'credit_cards' not in st.session_state:
        st.session_state.credit_cards = {
            "Nubank": {
                "limite_total": 5000.00,
                "limite_usado": 1230.50,
                "fatura_atual": 1230.50,
                "fechamento": 10,
                "vencimento": 15,
                "compras_parceladas": []
            },
            "Itaú": {
                "limite_total": 10000.00,
                "limite_usado": 3450.80,
                "fatura_atual": 3450.80,
                "fechamento": 5,
                "vencimento": 10,
                "compras_parceladas": []
            }
        }
    
    # Orçamentos
    if 'budgets' not in st.session_state:
        st.session_state.budgets = {
            "Alimentação": 800.00,
            "Transporte": 400.00,
            "Lazer": 500.00,
            "Moradia": 2000.00,
            "Saúde": 300.00
        }
    
    # Cofres
    if 'savings_vaults' not in st.session_state:
        st.session_state.savings_vaults = {
            "🚨 Reserva de Emergência": {"saldo": 3500.00, "meta": 12000.00, "cor": "#EF4444", "icon": "🚨"},
            "✈️ Viagem dos Sonhos": {"saldo": 2200.00, "meta": 8000.00, "cor": "#3B82F6", "icon": "✈️"},
            "🚗 Carro Novo": {"saldo": 5000.00, "meta": 45000.00, "cor": "#10B981", "icon": "🚗"},
        }
    
    # Financiamentos
    if 'financings' not in st.session_state:
        st.session_state.financings = [
            {
                "nome": "Moto Honda",
                "valor_total": 15000.00,
                "valor_pago": 5000.00,
                "parcelas_totais": 48,
                "parcelas_pagas": 12,
                "taxa_juros_anual": 0.12,
                "valor_parcela": 395.06
            }
        ]
    
    # Metas
    if 'financial_goals' not in st.session_state:
        st.session_state.financial_goals = []
    
    # Conquistas
    if 'achievements_list' not in st.session_state:
        st.session_state.achievements_list = [
            {"name": "Primeiro Passo", "description": "Adicionou sua primeira transação", "xp": 100, "icon": "🎯"},
            {"name": "Poupador", "description": "Economizou 20% da renda", "xp": 500, "icon": "💰"},
            {"name": "Investidor", "description": "Criou primeiro cofre", "xp": 300, "icon": "🏦"},
            {"name": "Disciplinado", "description": "7 dias de streak", "xp": 700, "icon": "🔥"},
            {"name": "Mestre", "description": "Atingiu nível 5", "xp": 1000, "icon": "👑"},
            {"name": "Previsor", "description": "Usou a previsão IA", "xp": 400, "icon": "🔮"},
        ]

# =========================
# SISTEMA DE STREAK
# =========================
def update_streak():
    today = datetime.now().date()
    last = st.session_state.last_login
    
    if last == today:
        return
    
    diff = (today - last).days
    
    if diff == 1:
        st.session_state.streak_days += 1
        add_xp(20 * st.session_state.streak_days)
        
        if st.session_state.streak_days >= 7:
            unlock_achievement("Disciplinado")
    elif diff > 1:
        st.session_state.streak_days = 1
    
    st.session_state.last_login = today

# =========================
# FUNÇÕES DE GAMIFICAÇÃO
# =========================
def add_xp(amount):
    st.session_state.user_xp += amount
    check_level_up()

def check_level_up():
    xp_needed = st.session_state.user_level * 1000
    if st.session_state.user_xp >= xp_needed:
        st.session_state.user_level += 1
        st.session_state.user_xp -= xp_needed
        if st.session_state.user_level >= 5:
            unlock_achievement("Mestre")
        return True
    return False

def unlock_achievement(achievement_name):
    if achievement_name not in st.session_state.achievements:
        st.session_state.achievements.append(achievement_name)
        add_xp(500)
        return True
    return False

def get_level_progress():
    xp_needed = st.session_state.user_level * 1000
    return (st.session_state.user_xp / xp_needed) * 100 if xp_needed > 0 else 0

# =========================
# IA AVANÇADA - PREVISÃO E PADRÕES
# =========================
def analyze_user_behavior():
    """Analisa comportamento do usuário e retorna perfil"""
    df = st.session_state.transactions.copy()
    
    if len(df) < 10:
        return {"perfil": "Iniciante", "confianca": 0, "padroes": []}
    
    total_gastos = abs(df[df['Valor'] < 0]['Valor'].sum())
    total_receitas = df[df['Valor'] > 0]['Valor'].sum()
    
    compras_por_dia = len(df[df['Valor'] < 0]) / max((df['Data'].max() - df['Data'].min()).days, 1)
    
    df['Dia_Semana'] = df['Data'].dt.dayofweek
    gastos_fds = abs(df[(df['Dia_Semana'] >= 5) & (df['Valor'] < 0)]['Valor'].sum())
    gastos_semana = abs(df[(df['Dia_Semana'] < 5) & (df['Valor'] < 0)]['Valor'].sum())
    
    taxa_poupanca = ((total_receitas - total_gastos) / total_receitas * 100) if total_receitas > 0 else 0
    
    if taxa_poupanca > 30 and compras_por_dia < 2:
        perfil = "Investidor Disciplinado"
    elif taxa_poupanca > 15:
        perfil = "Controlado"
    elif gastos_fds > gastos_semana * 1.5:
        perfil = "Gastador de Fim de Semana"
    elif compras_por_dia > 3:
        perfil = "Impulsivo"
    else:
        perfil = "Em Desenvolvimento"
    
    padroes = []
    gastos_por_dia = df[df['Valor'] < 0].groupby('Dia_Semana')['Valor'].sum().abs()
    if not gastos_por_dia.empty:
        dia_mais_gasto = gastos_por_dia.idxmax()
        nomes_dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
        padroes.append(f"📅 Gasta mais na {nomes_dias[dia_mais_gasto]}")
    
    gastos_por_cat = df[df['Valor'] < 0].groupby('Categoria')['Valor'].sum().abs()
    if not gastos_por_cat.empty:
        cat_principal = gastos_por_cat.idxmax()
        percentual = (gastos_por_cat.max() / gastos_por_cat.sum()) * 100
        padroes.append(f"🏷️ {percentual:.0f}% dos gastos em {cat_principal}")
    
    return {
        "perfil": perfil,
        "padroes": padroes,
        "taxa_poupanca": taxa_poupanca,
        "compras_por_dia": compras_por_dia,
        "confianca": min(len(df) / 50 * 100, 100)
    }

def predict_future_balance_advanced(days=90):
    """Previsão avançada com machine learning simples"""
    df = st.session_state.transactions.copy()
    
    if len(df) < 7:
        return None
    
    df['Data_Date'] = df['Data'].dt.date
    daily_balance = df.groupby('Data_Date')['Valor'].sum().cumsum().reset_index()
    daily_balance.columns = ['Data', 'Saldo_Acumulado']
    
    X = np.array(range(len(daily_balance))).reshape(-1, 1)
    y = daily_balance['Saldo_Acumulado'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    future_X = np.array(range(len(daily_balance), len(daily_balance) + days)).reshape(-1, 1)
    future_y = model.predict(future_X)
    
    if model.coef_[0] < 0:
        dias_ate_zero = abs(y[-1] / model.coef_[0]) if model.coef_[0] != 0 else float('inf')
        data_zero = datetime.now() + timedelta(days=int(dias_ate_zero)) if dias_ate_zero != float('inf') else None
    else:
        dias_ate_zero = float('inf')
        data_zero = None
    
    df['Dia_Semana'] = df['Data'].dt.dayofweek
    gastos_medios_dia = df[df['Valor'] < 0].groupby('Dia_Semana')['Valor'].mean().abs()
    
    dias_restantes = 30 - datetime.now().day
    saldo_atual = calculate_current_balance()
    gasto_diario_medio = abs(df[df['Valor'] < 0]['Valor'].tail(30).mean()) if len(df) >= 30 else abs(df[df['Valor'] < 0]['Valor'].mean())
    saldo_projetado = saldo_atual - (gasto_diario_medio * dias_restantes)
    
    return {
        "saldo_atual": saldo_atual,
        "saldo_projetado_fim_mes": saldo_projetado,
        "gasto_diario_medio": gasto_diario_medio if not pd.isna(gasto_diario_medio) else 0,
        "dias_ate_zero": dias_ate_zero,
        "data_zero": data_zero,
        "tendencia": "📈 Crescimento" if model.coef_[0] > 0 else "📉 Queda",
        "coeficiente": model.coef_[0],
        "gastos_por_dia_semana": gastos_medios_dia.to_dict() if not gastos_medios_dia.empty else {}
    }

def get_deep_insights():
    """Insights profundos baseados em IA"""
    insights = []
    
    behavior = analyze_user_behavior()
    prediction = predict_future_balance_advanced()
    
    if prediction:
        if prediction['saldo_projetado_fim_mes'] < 0:
            insights.append({
                "tipo": "critico",
                "titulo": "🚨 ALERTA: Saldo negativo projetado",
                "mensagem": f"Se continuar assim, seu saldo será de R$ {prediction['saldo_projetado_fim_mes']:.2f} no fim do mês.",
                "acao": f"Reduza gastos em pelo menos R$ {abs(prediction['saldo_projetado_fim_mes']):.2f}"
            })
        elif prediction['dias_ate_zero'] < 60 and prediction['dias_ate_zero'] != float('inf'):
            insights.append({
                "tipo": "aviso",
                "titulo": f"⚠️ Saldo pode zerar em {prediction['dias_ate_zero']:.0f} dias",
                "mensagem": f"Data estimada: {prediction['data_zero'].strftime('%d/%m/%Y') if prediction['data_zero'] else 'N/A'}",
                "acao": "Aumente sua receita ou reduza gastos fixos"
            })
        
        if prediction['coeficiente'] > 10:
            insights.append({
                "tipo": "positivo",
                "titulo": "🎉 Sua renda está crescendo!",
                "mensagem": f"Crescimento médio de R$ {prediction['coeficiente']:.2f} por dia",
                "acao": "Considere investir o excedente"
            })
    
    if behavior['compras_por_dia'] > 3:
        insights.append({
            "tipo": "aviso",
            "titulo": "🛒 Alta frequência de compras",
            "mensagem": f"Você faz {behavior['compras_por_dia']:.1f} compras por dia em média",
            "acao": "Tente consolidar compras para evitar gastos por impulso"
        })
    
    if behavior['taxa_poupanca'] < 10:
        insights.append({
            "tipo": "aviso",
            "titulo": "💰 Taxa de poupança muito baixa",
            "mensagem": f"Você economiza apenas {behavior['taxa_poupanca']:.1f}% da renda",
            "acao": "Meta recomendada: 20% (Regra 50/30/20)"
        })
    
    return insights, behavior, prediction

# =========================
# CARTÃO DE CRÉDITO
# =========================
def add_installment_purchase(card_name, description, total_amount, installments, category, purchase_date=None):
    if purchase_date is None:
        purchase_date = datetime.now()
    
    installment_value = total_amount / installments
    
    installments_list = []
    for i in range(installments):
        due_date = purchase_date + timedelta(days=30 * i)
        installments_list.append({
            "parcela": i + 1,
            "valor": installment_value,
            "data": due_date,
            "pago": False
        })
    
    purchase_record = {
        "descricao": description,
        "valor_total": total_amount,
        "parcelas": installments,
        "valor_parcela": installment_value,
        "data_compra": purchase_date,
        "categoria": category,
        "parcelas_detalhes": installments_list
    }
    
    st.session_state.credit_cards[card_name]["compras_parceladas"].append(purchase_record)
    st.session_state.credit_cards[card_name]["limite_usado"] += total_amount
    st.session_state.credit_cards[card_name]["fatura_atual"] += installment_value
    
    add_xp(30)
    return True

def calculate_credit_card_impact():
    impacto = {}
    
    for card_name, card_data in st.session_state.credit_cards.items():
        for purchase in card_data["compras_parceladas"]:
            for parcela in purchase["parcelas_detalhes"]:
                if not parcela["pago"]:
                    mes_ano = parcela["data"].strftime("%m/%Y")
                    if mes_ano not in impacto:
                        impacto[mes_ano] = 0
                    impacto[mes_ano] += parcela["valor"]
    
    return impacto

# =========================
# FUNÇÕES AUXILIARES
# =========================
def add_transaction(date, desc, val, cat, bank, tipo="Variável", metodo="Compra"):
    date = pd.to_datetime(date)
    new_row = pd.DataFrame({
        "Data": [date],
        "Descrição": [desc],
        "Valor": [val],
        "Categoria": [cat],
        "Tipo": [tipo],
        "Método": [metodo],
        "Banco": [bank],
        "Pago": [True]
    })
    
    st.session_state.transactions = pd.concat([st.session_state.transactions, new_row], ignore_index=True)
    
    if bank in st.session_state.banks:
        st.session_state.banks[bank]["saldo"] += val
    
    add_xp(10)
    
    if len(st.session_state.transactions) == 1:
        unlock_achievement("Primeiro Passo")

def calculate_current_balance():
    return sum(b["saldo"] for b in st.session_state.banks.values())

def calculate_monthly_expenses():
    current_month = datetime.now().month
    current_year = datetime.now().year
    
    monthly = st.session_state.transactions[
        (st.session_state.transactions['Data'].dt.month == current_month) &
        (st.session_state.transactions['Data'].dt.year == current_year) &
        (st.session_state.transactions['Valor'] < 0)
    ]
    return abs(monthly['Valor'].sum())

def add_to_vault(vault_name, amount):
    if vault_name in st.session_state.savings_vaults:
        st.session_state.savings_vaults[vault_name]["saldo"] += amount
        add_xp(50)
        unlock_achievement("Investidor")
        return True
    return False

def remove_from_vault(vault_name, amount):
    if vault_name in st.session_state.savings_vaults:
        if st.session_state.savings_vaults[vault_name]["saldo"] >= amount:
            st.session_state.savings_vaults[vault_name]["saldo"] -= amount
            return True
    return False

def calculate_daily_budget():
    current_balance = calculate_current_balance()
    days_left = 30 - datetime.now().day
    
    future_fixed = st.session_state.transactions[
        (st.session_state.transactions['Data'] > datetime.now()) &
        (st.session_state.transactions['Tipo'] == 'Fixo') &
        (st.session_state.transactions['Valor'] < 0)
    ]['Valor'].sum()
    
    available = current_balance + future_fixed
    daily_budget = available / days_left if days_left > 0 else 0
    
    return {
        'daily_budget': daily_budget,
        'days_left': days_left,
        'available': available,
        'status': 'good' if daily_budget > 100 else 'warning' if daily_budget > 0 else 'critical'
    }

def calculate_loan_interest(principal, months, annual_rate, payment_type="fixo"):
    monthly_rate = annual_rate / 12
    
    if payment_type == "fixo":
        if monthly_rate > 0:
            installment = principal * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        else:
            installment = principal / months
        
        total_amount = installment * months
        total_interest = total_amount - principal
    else:
        amortization = principal / months
        installments = []
        balance = principal
        
        for i in range(months):
            interest = balance * monthly_rate
            installment = amortization + interest
            installments.append(installment)
            balance -= amortization
        
        total_amount = sum(installments)
        total_interest = total_amount - principal
        installment = installments[0]
    
    return {
        "valor_parcela": installment,
        "total_pagar": total_amount,
        "total_juros": total_interest,
        "custo_efetivo": (total_amount / principal - 1) * 100
    }

# =========================
# INICIALIZAR DADOS E STREAK
# =========================
initialize_data()
update_streak()

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=80)
    st.title("FinanceFlow Pro")
    st.caption("🤖 Assistente Financeiro IA")
    
    level = st.session_state.user_level
    xp_progress = get_level_progress()
    
    st.markdown(f"""
    <div class="premium-card" style="padding: 16px; margin: 16px 0;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <div class="level-badge">Nível {level}</div>
            <div style="flex: 1;">
                <div style="background: #334155; height: 8px; border-radius: 4px;">
                    <div style="background: linear-gradient(90deg, #7C3AED 0%, #A78BFA 100%); 
                                width: {xp_progress}%; height: 100%; border-radius: 4px;"></div>
                </div>
            </div>
        </div>
        <p style="margin-top: 8px; color: #94A3B8; font-size: 12px;">
            ⭐ {st.session_state.user_xp} / {level * 1000} XP
        </p>
        <p style="margin-top: 4px; color: #F59E0B; font-size: 12px;">
            🔥 Streak: {st.session_state.streak_days} dias
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    menu = st.radio("📋 Navegação", 
                    ["🏠 Dashboard IA",
                     "🔮 Previsão IA",
                     "💳 Cartões",
                     "📊 Controle Total",
                     "💎 Modo Pobreza/Rico",
                     "➕ Transações",
                     "🏦 Bancos",
                     "💰 Financiamentos",
                     "🎯 Cofres",
                     "🏆 Conquistas",
                     "⚙️ Configurações"],
                    label_visibility="collapsed")
    
    st.divider()
    
    balance = calculate_current_balance()
    st.metric("💰 Saldo Total", f"R$ {balance:,.2f}")
    
    st.write("**🕐 Últimas Transações**")
    last_3 = st.session_state.transactions.nlargest(3, 'Data')
    for _, trans in last_3.iterrows():
        color = "#10B981" if trans['Valor'] > 0 else "#EF4444"
        st.markdown(f"""
        <div style="margin: 5px 0; padding: 8px; background: #1E293B; border-radius: 6px;">
            <div style="display: flex; justify-content: space-between;">
                <span style="font-size: 12px;">{trans['Descrição'][:15]}</span>
                <span style="color: {color}; font-size: 12px;">R$ {trans['Valor']:.2f}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# =========================
# DASHBOARD PRINCIPAL
# =========================
if menu == "🏠 Dashboard IA":
    st.title("💎 Dashboard Inteligente")
    st.caption(f"Atualizado em: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    
    insights, behavior, prediction = get_deep_insights()
    
    if insights:
        st.subheader("🧠 Insights da IA")
        cols = st.columns(min(len(insights), 2))
        
        for i, insight in enumerate(insights[:2]):
            with cols[i]:
                if insight['tipo'] == 'critico':
                    st.markdown(f"""
                    <div class="alert-premium animate-in">
                        <h4>{insight['titulo']}</h4>
                        <p>{insight['mensagem']}</p>
                        <p><strong>💡 {insight['acao']}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
                elif insight['tipo'] == 'aviso':
                    st.markdown(f"""
                    <div class="alert-warning animate-in">
                        <h4>{insight['titulo']}</h4>
                        <p>{insight['mensagem']}</p>
                        <p><strong>💡 {insight['acao']}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="alert-success animate-in">
                        <h4>{insight['titulo']}</h4>
                        <p>{insight['mensagem']}</p>
                        <p><strong>💡 {insight['acao']}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
    
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    
    current_balance = calculate_current_balance()
    monthly_income = st.session_state.transactions[st.session_state.transactions['Valor'] > 0]['Valor'].sum()
    monthly_expenses = calculate_monthly_expenses()
    savings = monthly_income - monthly_expenses
    
    with col1:
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">💰 Saldo Atual</div>
            <div class="metric-value-large">R$ {current_balance:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">📈 Economia</div>
            <div class="metric-value-large">R$ {savings:,.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        savings_rate = (savings / monthly_income * 100) if monthly_income > 0 else 0
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">📊 Taxa de Economia</div>
            <div class="metric-value-large">{savings_rate:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.write("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Gastos por Categoria")
        expenses = st.session_state.transactions[st.session_state.transactions['Valor'] < 0]
        if not expenses.empty:
            fig = px.pie(expenses, values='Valor', names='Categoria', 
                        template='plotly_dark', hole=0.4)
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📋 Últimas Transações")
        recent = st.session_state.transactions.nlargest(5, 'Data')
        for _, trans in recent.iterrows():
            color = "#10B981" if trans['Valor'] > 0 else "#EF4444"
            icon = "📥" if trans['Valor'] > 0 else "📤"
            st.markdown(f"""
            <div class="transaction-card">
                <div style="display: flex; justify-content: space-between;">
                    <span><b>{icon} {trans['Descrição']}</b><br>
                    <small>{trans['Data'].strftime('%d/%m/%Y')} • {trans['Categoria']}</small></span>
                    <span style="color: {color}; font-weight: bold;">R$ {trans['Valor']:.2f}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

# =========================
# PREVISÃO IA
# =========================
elif menu == "🔮 Previsão IA":
    st.title("🔮 Previsão Financeira com IA")
    
    insights, behavior, prediction = get_deep_insights()
    unlock_achievement("Previsor")
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center;">
        <h2>🧠 Seu Perfil Financeiro</h2>
        <div class="metric-value-large">{behavior['perfil']}</div>
        <p>Confiança: {behavior['confianca']:.0f}%</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    
    st.subheader("📊 Padrões Detectados")
    if behavior['padroes']:
        for padrao in behavior['padroes']:
            st.info(padrao)
    else:
        st.info("Registre mais transações para detectar padrões")
    
    st.write("---")
    
    if prediction:
        st.subheader("🔮 Previsão para o Futuro")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                "Saldo Projetado (fim do mês)",
                f"R$ {prediction['saldo_projetado_fim_mes']:.2f}",
                delta=f"R$ {prediction['saldo_projetado_fim_mes'] - prediction['saldo_atual']:.2f}"
            )
        
        with col2:
            st.metric(
                "Gasto Diário Médio",
                f"R$ {prediction['gasto_diario_medio']:.2f}"
            )
        
        with col3:
            if prediction['dias_ate_zero'] != float('inf'):
                st.metric(
                    "Dias até zerar",
                    f"{prediction['dias_ate_zero']:.0f} dias",
                    delta=f"Data: {prediction['data_zero'].strftime('%d/%m/%Y') if prediction['data_zero'] else 'N/A'}"
                )
            else:
                st.metric("Dias até zerar", "∞ (Saldo crescendo)")
        
        st.write("---")
        st.subheader("📈 Projeção de Saldo - Próximos 90 dias")
        
        dias = 90
        saldo_atual = prediction['saldo_atual']
        gasto_diario = prediction['gasto_diario_medio']
        
        projecao = [saldo_atual - (gasto_diario * i) for i in range(dias)]
        datas_futuras = [datetime.now() + timedelta(days=i) for i in range(dias)]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=datas_futuras,
            y=projecao,
            mode='lines',
            name='Projeção',
            line=dict(color='#7C3AED', width=3)
        ))
        
        fig.add_hline(y=0, line_dash="dash", line_color="#EF4444")
        
        fig.update_layout(
            template='plotly_dark',
            title='Projeção de Saldo',
            xaxis_title='Data',
            yaxis_title='Saldo (R$)',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

# =========================
# CARTÕES DE CRÉDITO
# =========================
elif menu == "💳 Cartões":
    st.title("💳 Gestão de Cartões de Crédito")
    
    tab1, tab2, tab3 = st.tabs(["📊 Visão Geral", "🛒 Nova Compra", "📅 Parcelas Futuras"])
    
    with tab1:
        st.subheader("Limites e Faturas")
        
        for card_name, card_data in st.session_state.credit_cards.items():
            limite_usado_percent = (card_data['limite_usado'] / card_data['limite_total']) * 100
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown(f"""
                <div class="premium-card">
                    <h3>💳 {card_name}</h3>
                    <h2>R$ {card_data['limite_total'] - card_data['limite_usado']:.2f}</h2>
                    <p>disponível de R$ {card_data['limite_total']:.2f}</p>
                    <div style="background: #334155; height: 8px; border-radius: 4px;">
                        <div style="background: {'#EF4444' if limite_usado_percent > 80 else '#10B981'}; 
                                    width: {limite_usado_percent}%; height: 100%; border-radius: 4px;"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.metric("Fatura Atual", f"R$ {card_data['fatura_atual']:.2f}")
                st.metric("Fechamento", f"Dia {card_data['fechamento']}")
            
            with col3:
                st.metric("Vencimento", f"Dia {card_data['vencimento']}")
                dias_ate_vencimento = (datetime.now().replace(day=card_data['vencimento']) - datetime.now()).days
                if dias_ate_vencimento < 0:
                    dias_ate_vencimento += 30
                st.metric("Dias até vencer", f"{dias_ate_vencimento} dias")
    
    with tab2:
        st.subheader("🛒 Registrar Compra Parcelada")
        
        with st.form("installment_purchase"):
            col1, col2 = st.columns(2)
            
            with col1:
                card = st.selectbox("Cartão", list(st.session_state.credit_cards.keys()))
                desc = st.text_input("Descrição")
                valor = st.number_input("Valor Total (R$)", min_value=0.0, step=10.0)
                parcelas = st.number_input("Número de Parcelas", min_value=1, max_value=24, value=1)
            
            with col2:
                categoria = st.selectbox("Categoria", ["Alimentação", "Transporte", "Lazer", "Moradia", "Saúde", "Outros"])
                data_compra = st.date_input("Data da Compra", datetime.now())
            
            if valor > 0 and parcelas > 0:
                valor_parcela = valor / parcelas
                st.info(f"💳 {parcelas}x de R$ {valor_parcela:.2f}")
            
            if st.form_submit_button("💾 Registrar Compra", use_container_width=True):
                if desc and valor > 0:
                    add_installment_purchase(card, desc, valor, parcelas, categoria, data_compra)
                    st.success(f"✅ Compra parcelada registrada!")
                    st.balloons()
                    st.rerun()
    
    with tab3:
        st.subheader("📅 Impacto das Parcelas Futuras")
        
        impacto = calculate_credit_card_impact()
        
        if impacto:
            df_impacto = pd.DataFrame([
                {"Mês/Ano": k, "Total de Parcelas": v}
                for k, v in sorted(impacto.items())
            ])
            
            fig = px.bar(df_impacto, x="Mês/Ano", y="Total de Parcelas",
                        title="Gasto com Parcelas nos Próximos Meses",
                        template='plotly_dark',
                        color_discrete_sequence=['#7C3AED'])
            st.plotly_chart(fig, use_container_width=True)
        
        st.write("---")
        st.subheader("📋 Parcelas Pendentes")
        
        for card_name, card_data in st.session_state.credit_cards.items():
            for purchase in card_data["compras_parceladas"]:
                for parcela in purchase["parcelas_detalhes"]:
                    if not parcela["pago"]:
                        st.markdown(f"""
                        <div style="padding: 10px; background: #1E293B; border-radius: 8px; margin: 5px 0;">
                            <div style="display: flex; justify-content: space-between;">
                                <span>
                                    <b>{purchase['descricao']}</b> ({parcela['parcela']}/{purchase['parcelas']})<br>
                                    <small>{card_name} • Vence: {parcela['data'].strftime('%d/%m/%Y')}</small>
                                </span>
                                <span style="color: #EF4444; font-weight: bold;">
                                    R$ {parcela['valor']:.2f}
                                </span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

# =========================
# MODO CONTROLE TOTAL
# =========================
elif menu == "📊 Controle Total":
    st.title("📊 Modo Controle Total")
    st.caption("Saiba exatamente quanto pode gastar hoje")
    
    daily = calculate_daily_budget()
    
    status_color = '#10B981' if daily['status'] == 'good' else '#F59E0B' if daily['status'] == 'warning' else '#EF4444'
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center; padding: 48px;">
        <div class="metric-label-premium">Você pode gastar hoje</div>
        <div class="metric-value-large" style="font-size: 72px; color: {status_color};">
            R$ {daily['daily_budget']:.2f}
        </div>
        <p style="color: #94A3B8; margin-top: 16px;">
            Faltam {daily['days_left']} dias para o fim do mês<br/>
            Saldo disponível: R$ {daily['available']:.2f}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Próximos Gastos Fixos")
        future_fixed = st.session_state.transactions[
            (st.session_state.transactions['Data'] > datetime.now()) &
            (st.session_state.transactions['Tipo'] == 'Fixo')
        ].sort_values('Data')
        
        if not future_fixed.empty:
            for _, trans in future_fixed.head(5).iterrows():
                days_left = (trans['Data'] - datetime.now()).days
                st.markdown(f"""
                <div style="padding: 10px; background: #1E293B; border-radius: 8px; margin: 5px 0;">
                    <div style="display: flex; justify-content: space-between;">
                        <span><b>{trans['Descrição']}</b><br>
                        <small>{trans['Data'].strftime('%d/%m/%Y')} • em {days_left} dias</small></span>
                        <span style="color: #EF4444;">R$ {abs(trans['Valor']):.2f}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("Nenhum gasto fixo programado")
    
    with col2:
        st.subheader("💡 Recomendações")
        
        if daily['daily_budget'] < 50:
            st.warning("⚠️ Orçamento diário está baixo. Evite gastos não essenciais.")
        elif daily['daily_budget'] > 200:
            st.success("✅ Você tem uma boa margem diária. Considere investir o excedente.")
        else:
            st.info("ℹ️ Mantenha o controle dos seus gastos diários.")

# =========================
# MODO POBREZA/RICO
# =========================
elif menu == "💎 Modo Pobreza/Rico":
    st.title("💎 Simulador de Impacto Financeiro")
    st.caption("Veja como pequenas mudanças impactam seu futuro")
    
    col1, col2 = st.columns(2)
    
    monthly_expenses = calculate_monthly_expenses()
    monthly_income = st.session_state.transactions[st.session_state.transactions['Valor'] > 0]['Valor'].sum()
    
    with col1:
        st.markdown("""
        <div class="mode-card mode-poor">
            <h2 style="color: white;">🔴 Modo Atual</h2>
            <p style="color: rgba(255,255,255,0.9);">Seus gastos atuais</p>
        </div>
        """, unsafe_allow_html=True)
        st.metric("Gasto Mensal", f"R$ {monthly_expenses:.2f}")
        st.metric("Economia Mensal", f"R$ {monthly_income - monthly_expenses:.2f}")
    
    with col2:
        st.markdown("""
        <div class="mode-card mode-rich">
            <h2 style="color: white;">🟢 Modo Otimizado</h2>
            <p style="color: rgba(255,255,255,0.9);">Com pequenas mudanças</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("**Quanto pode economizar:**")
        cut_delivery = st.slider("Reduzir delivery em %", 0, 100, 50)
        cut_subscriptions = st.slider("Reduzir assinaturas em %", 0, 100, 30)
        cut_impulse = st.slider("Reduzir compras por impulso em %", 0, 100, 70)
        
        delivery_expense = abs(st.session_state.transactions[
            (st.session_state.transactions['Descrição'].str.contains('iFood|Uber|Rappi', case=False, na=False)) &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        subscription_expense = abs(st.session_state.transactions[
            (st.session_state.transactions['Método'].str.contains('Assinatura|Débito Automático', case=False, na=False)) &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        total_savings = (delivery_expense * cut_delivery / 100) + (subscription_expense * cut_subscriptions / 100) + (monthly_expenses * 0.1 * cut_impulse / 100)
        new_expenses = monthly_expenses - total_savings
        new_savings = monthly_income - new_expenses
        
        st.metric("Novo Gasto", f"R$ {new_expenses:.2f}", delta=f"-R$ {total_savings:.2f}")
        st.metric("Nova Economia", f"R$ {new_savings:.2f}", delta=f"+R$ {total_savings:.2f}")
    
    st.write("---")
    
    months = st.slider("Meses de projeção", 6, 60, 12)
    
    current_savings = monthly_income - monthly_expenses
    optimized_savings = new_savings
    difference = (optimized_savings - current_savings) * months
    
    st.markdown(f"""
    <div class="insight-card">
        <h2>🚀 Impacto em {months} meses</h2>
        <p style="font-size: 48px; font-weight: 800;">R$ {difference:,.2f}</p>
        <p>Com pequenas mudanças, você terá <strong>R$ {difference:,.2f}</strong> a mais!</p>
    </div>
    """, unsafe_allow_html=True)

# =========================
# TRANSAÇÕES
# =========================
elif menu == "➕ Transações":
    st.title("➕ Gerenciar Transações")
    
    tab1, tab2 = st.tabs(["✨ Nova Transação", "📋 Histórico"])
    
    with tab1:
        with st.form("quick_transaction"):
            st.subheader("Adicionar Transação Rápida")
            
            col1, col2 = st.columns(2)
            with col1:
                desc = st.text_input("Descrição", placeholder="Ex: Café, Uber, Salário")
                val = st.number_input("Valor (negativo para gastos)", value=0.0, step=0.01)
                cat = st.selectbox("Categoria", ["Alimentação", "Transporte", "Lazer", "Moradia", "Saúde", "Receita", "Outros"])
            with col2:
                bank = st.selectbox("Banco", list(st.session_state.banks.keys()))
                tipo = st.selectbox("Tipo", ["Variável", "Fixo"])
                metodo = st.selectbox("Método", ["Pix Recebido", "Pix Enviado", "Compra", "Débito Automático", "Transferência"])
            
            if st.form_submit_button("💾 Salvar Transação", use_container_width=True):
                if desc and val != 0:
                    add_transaction(datetime.now(), desc, val, cat, bank, tipo, metodo)
                    st.success(f"✅ Transação de R$ {val:.2f} salva!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Preencha a descrição e um valor diferente de zero!")
    
    with tab2:
        st.subheader("📋 Histórico de Transações")
        
        df_display = st.session_state.transactions.sort_values('Data', ascending=False)
        st.dataframe(df_display, use_container_width=True)
        
        st.write("---")
        st.subheader("🗑️ Excluir Transação")
        
        if len(df_display) > 0:
            selected_idx = st.selectbox(
                "Selecione a transação para excluir:",
                range(len(df_display)),
                format_func=lambda x: f"{df_display.iloc[x]['Data'].strftime('%d/%m/%Y')} - {df_display.iloc[x]['Descrição']} - R$ {df_display.iloc[x]['Valor']:.2f}"
            )
            
            if st.button("🗑️ EXCLUIR", type="primary"):
                trans = df_display.iloc[selected_idx]
                original_idx = st.session_state.transactions[
                    (st.session_state.transactions['Data'] == trans['Data']) &
                    (st.session_state.transactions['Descrição'] == trans['Descrição']) &
                    (st.session_state.transactions['Valor'] == trans['Valor'])
                ].index[0]
                
                st.session_state.transactions = st.session_state.transactions.drop(original_idx).reset_index(drop=True)
                st.success("✅ Transação excluída!")
                st.rerun()

# =========================
# BANCOS
# =========================
elif menu == "🏦 Bancos":
    st.title("🏦 Meus Bancos")
    
    total_balance = calculate_current_balance()
    st.metric("💰 Saldo Total", f"R$ {total_balance:.2f}")
    
    st.write("---")
    
    cols = st.columns(len(st.session_state.banks))
    
    for i, (name, info) in enumerate(st.session_state.banks.items()):
        with cols[i]:
            percentage = (info['saldo'] / total_balance * 100) if total_balance > 0 else 0
            
            st.markdown(f"""
            <div class="premium-card" style="text-align: center;">
                <span style="font-size: 48px;">{info['icon']}</span>
                <h3>{name}</h3>
                <h2 style="color: {'#10B981' if info['saldo'] > 0 else '#EF4444'}">
                    R$ {info['saldo']:,.2f}
                </h2>
                <p>{percentage:.1f}% do total</p>
                <div style="background: #334155; height: 4px; border-radius: 2px; margin: 8px 0;">
                    <div style="background: {info['cor']}; width: {percentage}%; height: 100%; border-radius: 2px;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            with st.expander(f"✏️ Editar {name}"):
                new_balance = st.number_input("Saldo", value=info['saldo'], step=0.01, key=f"bal_{name}")
                if st.button(f"Atualizar", key=f"upd_{name}"):
                    st.session_state.banks[name]['saldo'] = new_balance
                    st.success(f"{name} atualizado!")
                    st.rerun()

# =========================
# FINANCIAMENTOS
# =========================
elif menu == "💰 Financiamentos":
    st.title("💰 Gestão de Financiamentos")
    
    tab1, tab2 = st.tabs(["📊 Meus Financiamentos", "🔮 Simulador"])
    
    with tab1:
        st.subheader("📊 Financiamentos Ativos")
        
        if st.session_state.financings:
            for idx, financing in enumerate(st.session_state.financings):
                with st.expander(f"📝 {financing['nome']} - R$ {financing['valor_total']:,.2f}", expanded=True):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        progress = financing['valor_pago'] / financing['valor_total']
                        st.progress(progress, text=f"Progresso: {progress:.1%}")
                        
                        valor_restante = financing['valor_total'] - financing['valor_pago']
                        st.metric("Valor Restante", f"R$ {valor_restante:,.2f}")
                        st.metric("Parcelas", f"{financing['parcelas_pagas']}/{financing['parcelas_totais']}")
                    
                    with col2:
                        st.metric("Valor Total", f"R$ {financing['valor_total']:,.2f}")
                        st.metric("Valor Pago", f"R$ {financing['valor_pago']:,.2f}")
                        st.metric("Taxa Anual", f"{financing['taxa_juros_anual']*100:.1f}%")
                    
                    st.write("---")
                    
                    pagamento = st.number_input(
                        "Valor do Pagamento",
                        min_value=0.0,
                        max_value=valor_restante,
                        value=financing.get('valor_parcela', 0),
                        step=10.0,
                        key=f"pay_{idx}"
                    )
                    
                    if st.button(f"💸 Registrar Pagamento", key=f"btn_{idx}"):
                        if pagamento > 0:
                            st.session_state.financings[idx]['valor_pago'] += pagamento
                            st.session_state.financings[idx]['parcelas_pagas'] += 1
                            add_transaction(
                                datetime.now(),
                                f"Pagamento {financing['nome']}",
                                -pagamento,
                                "Financiamento",
                                list(st.session_state.banks.keys())[0],
                                "Variável",
                                "Débito Automático"
                            )
                            st.success(f"✅ Pagamento de R$ {pagamento:.2f} registrado!")
                            st.rerun()
        else:
            st.info("📝 Nenhum financiamento cadastrado.")
    
    with tab2:
        st.subheader("🔮 Simulador de Financiamentos")
        
        col1, col2 = st.columns(2)
        
        with col1:
            sim_valor = st.number_input("Valor do Financiamento", value=50000.0, step=1000.0)
            sim_entrada = st.number_input("Entrada", value=10000.0, step=1000.0)
            sim_parcelas = st.slider("Número de Parcelas", 6, 360, 36)
        
        with col2:
            sim_juros = st.slider("Taxa de Juros Anual (%)", 0.0, 30.0, 12.0, 0.5)
            sim_sistema = st.selectbox("Sistema", ["Price (Parcelas Fixas)", "SAC (Decrescente)"])
        
        valor_financiado = sim_valor - sim_entrada
        
        if valor_financiado > 0:
            payment_type = "fixo" if "Price" in sim_sistema else "sac"
            calculo = calculate_loan_interest(valor_financiado, sim_parcelas, sim_juros / 100, payment_type)
            
            st.write("---")
            st.subheader("📊 Resultado")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Valor da Parcela", f"R$ {calculo['valor_parcela']:.2f}")
            with col2:
                st.metric("Total a Pagar", f"R$ {calculo['total_pagar']:.2f}")
            with col3:
                st.metric("Total de Juros", f"R$ {calculo['total_juros']:.2f}")

# =========================
# COFRES
# =========================
elif menu == "🎯 Cofres":
    st.title("🎯 Meus Cofres")
    
    total_saved = sum(v["saldo"] for v in st.session_state.savings_vaults.values())
    total_goals = sum(v["meta"] for v in st.session_state.savings_vaults.values())
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("💰 Total Guardado", f"R$ {total_saved:.2f}")
    with col2:
        progresso = (total_saved / total_goals * 100) if total_goals > 0 else 0
        st.metric("📈 Progresso Geral", f"{progresso:.1f}%")
    
    st.write("---")
    
    cols = st.columns(min(len(st.session_state.savings_vaults), 3))
    
    for i, (name, data) in enumerate(st.session_state.savings_vaults.items()):
        with cols[i % 3]:
            progress = (data["saldo"] / data["meta"]) * 100 if data["meta"] > 0 else 0
            
            st.markdown(f"""
            <div class="premium-card" style="border-top: 4px solid {data['cor']};">
                <h3>{data['icon']} {name}</h3>
                <h2>R$ {data['saldo']:,.2f}</h2>
                <p>de R$ {data['meta']:,.2f}</p>
                <div style="background: #334155; height: 8px; border-radius: 4px;">
                    <div style="background: {data['cor']}; width: {min(progress, 100)}%; 
                                height: 100%; border-radius: 4px;"></div>
                </div>
                <p style="margin-top: 8px;">{progress:.1f}% concluído</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"➕ Depositar", key=f"dep_{name}"):
                    add_to_vault(name, 100)
                    st.rerun()
            with col2:
                if st.button(f"➖ Resgatar", key=f"res_{name}"):
                    remove_from_vault(name, 50)
                    st.rerun()

# =========================
# CONQUISTAS
# =========================
elif menu == "🏆 Conquistas":
    st.title("🏆 Sistema de Conquistas")
    
    level = st.session_state.user_level
    xp = st.session_state.user_xp
    xp_progress = get_level_progress()
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center;">
        <div class="level-badge" style="font-size: 24px; padding: 16px 32px;">
            Nível {level}
        </div>
        <div style="margin: 24px 0;">
            <div style="background: #334155; height: 16px; border-radius: 8px;">
                <div style="background: linear-gradient(90deg, #7C3AED 0%, #A78BFA 100%); 
                            width: {xp_progress}%; height: 100%; border-radius: 8px;"></div>
            </div>
            <p style="margin-top: 8px;">{xp} / {level * 1000} XP</p>
        </div>
        <p>🔥 Streak: {st.session_state.streak_days} dias consecutivos</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    st.subheader("🏅 Conquistas")
    
    cols = st.columns(3)
    for i, achievement in enumerate(st.session_state.achievements_list):
        with cols[i % 3]:
            unlocked = achievement['name'] in st.session_state.achievements
            
            st.markdown(f"""
            <div class="achievement-card" style="opacity: {1 if unlocked else 0.5};">
                <span style="font-size: 48px;">{achievement['icon']}</span>
                <h4>{achievement['name']}</h4>
                <p>{achievement['description']}</p>
                <p><strong>+{achievement['xp']} XP</strong></p>
                {'<p style="color: #10B981;">✅ Desbloqueado</p>' if unlocked else '<p>🔒 Bloqueado</p>'}
            </div>
            """, unsafe_allow_html=True)

# =========================
# CONFIGURAÇÕES
# =========================
elif menu == "⚙️ Configurações":
    st.title("⚙️ Configurações")
    
    tab1, tab2, tab3 = st.tabs(["💾 Dados", "📤 Exportar", "ℹ️ Sobre"])
    
    with tab1:
        st.subheader("Gerenciar Dados")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Total de Transações", len(st.session_state.transactions))
            st.metric("Bancos", len(st.session_state.banks))
        with col2:
            st.metric("Financiamentos", len(st.session_state.financings))
            st.metric("Cofres", len(st.session_state.savings_vaults))
        
        st.write("---")
        
        if st.button("🔄 Resetar Todos os Dados", type="primary"):
            confirm = st.text_input("Digite 'CONFIRMAR' para resetar:")
            if confirm == "CONFIRMAR":
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.success("✅ Dados resetados! Recarregue a página.")
                st.rerun()
    
    with tab2:
        st.subheader("Exportar Dados")
        
        if st.button("💾 Exportar Backup Completo (JSON)"):
            data = {
                'transactions': st.session_state.transactions.to_dict('records'),
                'banks': st.session_state.banks,
                'credit_cards': st.session_state.credit_cards,
                'financings': st.session_state.financings,
                'budgets': st.session_state.budgets,
                'savings_vaults': st.session_state.savings_vaults,
                'user_level': st.session_state.user_level,
                'user_xp': st.session_state.user_xp,
                'achievements': st.session_state.achievements,
                'streak_days': st.session_state.streak_days
            }
            backup_json = json.dumps(data, default=str, indent=2)
            st.download_button(
                "📥 Baixar Backup",
                backup_json,
                f"financeflow_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                "application/json"
            )
    
    with tab3:
        st.markdown("""
        # 💎 FinanceFlow Pro v6.0
        
        **O Assistente Financeiro Definitivo**
        
        ### 🧠 Novas Funcionalidades
        
        - **🔮 Previsão IA** - Machine learning para prever seu futuro financeiro
        - **💳 Cartões de Crédito** - Controle total de limites e parcelas
        - **🔥 Sistema de Streak** - Acompanhe dias consecutivos de uso
        - **📊 Análise de Perfil** - IA identifica seu comportamento financeiro
        - **🎯 Insights Profundos** - Alertas baseados em padrões reais
        
        ### 🎮 Gamificação Avançada
        
        - **Níveis 1-10** - Evolua conforme usa o app
        - **7 Conquistas** - Desbloqueie ao atingir metas
        - **Streak Diário** - Mantenha a disciplina
        
        ### 📱 Em Breve
        
        - Integração real com Open Finance
        - App mobile nativo
        - Sincronização na nuvem
        
        ---
        **Transforme sua vida financeira com IA!**
        """)

# =========================
# RODAPÉ
# =========================
st.write("---")
st.caption("💎 FinanceFlow Pro v6.0 - O Assistente Financeiro com Inteligência Artificial Avançada")