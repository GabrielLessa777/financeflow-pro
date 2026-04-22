import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import calendar
import json
from io import BytesIO
import hashlib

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

    /* Cards Premium */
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

    /* Métricas */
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

    /* Insight Cards */
    .insight-card {
        background: linear-gradient(135deg, #7C3AED 0%, #A78BFA 100%);
        border-radius: 16px;
        padding: 20px;
        color: white;
        position: relative;
        overflow: hidden;
    }
    
    .insight-card::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: pulse 4s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.1); opacity: 0.3; }
    }

    /* Alertas */
    .alert-premium {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
        border-left: 4px solid var(--danger);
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
    
    .alert-success {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
        border-left: 4px solid var(--success);
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
    }

    /* Botões Premium */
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

    /* Sidebar Premium */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617 0%, #0F172A 100%);
        border-right: 1px solid rgba(124, 58, 237, 0.2);
    }

    /* Progress Bar Premium */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--primary) 0%, var(--primary-light) 100%);
        border-radius: 10px;
    }

    /* Tabs Premium */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: var(--card-bg);
        border-radius: 12px;
        padding: 12px 24px;
        color: #94A3B8;
        font-weight: 500;
        border: 1px solid var(--border-color);
        transition: all 0.3s;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        border-color: var(--primary);
        color: white;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
        color: white;
        border-color: var(--primary);
    }

    /* Modo Pobreza/Rico */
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
    
    .mode-card:hover {
        transform: scale(1.05);
    }

    /* Gamificação */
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

    /* Animações */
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
    
    .animate-in {
        animation: slideIn 0.5s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# SISTEMA DE GAMIFICAÇÃO
# =========================
class GamificationSystem:
    def __init__(self):
        if 'user_level' not in st.session_state:
            st.session_state.user_level = 1
        if 'user_xp' not in st.session_state:
            st.session_state.user_xp = 0
        if 'achievements' not in st.session_state:
            st.session_state.achievements = []
        if 'streak_days' not in st.session_state:
            st.session_state.streak_days = 0
    
    def add_xp(self, amount):
        st.session_state.user_xp += amount
        self.check_level_up()
    
    def check_level_up(self):
        xp_needed = st.session_state.user_level * 1000
        if st.session_state.user_xp >= xp_needed:
            st.session_state.user_level += 1
            st.session_state.user_xp -= xp_needed
            return True
        return False
    
    def unlock_achievement(self, achievement_name):
        if achievement_name not in st.session_state.achievements:
            st.session_state.achievements.append(achievement_name)
            self.add_xp(500)
            return True
        return False
    
    def get_level_progress(self):
        xp_needed = st.session_state.user_level * 1000
        return (st.session_state.user_xp / xp_needed) * 100

# =========================
# SISTEMA DE IA FINANCEIRA
# =========================
class FinancialAI:
    def __init__(self, transactions_df, budgets, goals):
        self.transactions = transactions_df
        self.budgets = budgets
        self.goals = goals
    
    def analyze_spending_patterns(self):
        """Analisa padrões de gasto e retorna insights"""
        insights = []
        
        # Gastos por categoria
        recent_expenses = self.transactions[
            (self.transactions['Valor'] < 0) &
            (self.transactions['Data'] >= datetime.now() - timedelta(days=30))
        ]
        
        if not recent_expenses.empty:
            category_totals = recent_expenses.groupby('Categoria')['Valor'].sum().abs()
            
            # Verificar categorias acima do orçamento
            for cat, spent in category_totals.items():
                if cat in self.budgets:
                    budget = self.budgets[cat]
                    if spent > budget:
                        percent_over = ((spent - budget) / budget) * 100
                        insights.append({
                            'type': 'warning',
                            'title': f'⚠️ Gastos elevados em {cat}',
                            'message': f'Você gastou {percent_over:.0f}% acima do orçamento em {cat}.',
                            'action': f'Reduza gastos em R$ {spent - budget:.2f} para voltar ao orçamento.'
                        })
            
            # Análise de tendências
            if len(recent_expenses) >= 15:
                first_half = recent_expenses.head(len(recent_expenses)//2)['Valor'].sum()
                second_half = recent_expenses.tail(len(recent_expenses)//2)['Valor'].sum()
                
                if abs(second_half) > abs(first_half) * 1.2:
                    insights.append({
                        'type': 'warning',
                        'title': '📈 Tendência de aumento de gastos',
                        'message': 'Seus gastos aumentaram 20% na segunda metade do mês.',
                        'action': 'Revise suas despesas recentes para identificar o motivo.'
                    })
        
        # Análise de economia
        total_income = self.transactions[self.transactions['Valor'] > 0]['Valor'].sum()
        total_expenses = abs(self.transactions[self.transactions['Valor'] < 0]['Valor'].sum())
        
        if total_income > 0:
            savings_rate = ((total_income - total_expenses) / total_income) * 100
            
            if savings_rate < 10:
                insights.append({
                    'type': 'warning',
                    'title': '💰 Taxa de economia baixa',
                    'message': f'Sua taxa de economia é de apenas {savings_rate:.1f}%.',
                    'action': 'Tente economizar pelo menos 20% da sua renda mensal.'
                })
            elif savings_rate > 30:
                insights.append({
                    'type': 'success',
                    'title': '🎉 Excelente taxa de economia!',
                    'message': f'Você está economizando {savings_rate:.1f}% da sua renda!',
                    'action': 'Considere investir esse dinheiro extra.'
                })
        
        return insights
    
    def predict_future_balance(self, days=30):
        """Prevê saldo futuro baseado em padrões atuais"""
        daily_avg_expense = abs(self.transactions[
            (self.transactions['Valor'] < 0) &
            (self.transactions['Data'] >= datetime.now() - timedelta(days=30))
        ]['Valor'].mean())
        
        daily_avg_income = self.transactions[
            (self.transactions['Valor'] > 0) &
            (self.transactions['Data'] >= datetime.now() - timedelta(days=30))
        ]['Valor'].mean()
        
        current_balance = sum(b["saldo"] for b in st.session_state.banks.values())
        
        projected_balance = current_balance + (daily_avg_income - daily_avg_expense) * days
        
        return {
            'current': current_balance,
            'projected': projected_balance,
            'daily_net': daily_avg_income - daily_avg_expense,
            'days_to_zero': abs(current_balance / (daily_avg_expense - daily_avg_income)) if daily_avg_expense > daily_avg_income else float('inf')
        }
    
    def get_smart_suggestions(self):
        """Sugestões inteligentes de economia"""
        suggestions = []
        
        # Identificar assinaturas não usadas
        subscriptions = self.transactions[
            (self.transactions['Método'] == 'Assinatura') &
            (self.transactions['Valor'] < 0)
        ]
        
        if len(subscriptions) > 2:
            total_subscriptions = abs(subscriptions['Valor'].sum())
            suggestions.append({
                'icon': '📺',
                'title': 'Revisão de Assinaturas',
                'description': f'Você tem {len(subscriptions)} assinaturas totalizando R$ {total_subscriptions:.2f}/mês',
                'potential_savings': total_subscriptions * 0.3,
                'difficulty': 'Fácil'
            })
        
        # Identificar gastos com delivery
        delivery_expenses = self.transactions[
            (self.transactions['Descrição'].str.contains('iFood|Uber Eats|Rappi', case=False, na=False)) &
            (self.transactions['Valor'] < 0)
        ]
        
        if len(delivery_expenses) > 5:
            total_delivery = abs(delivery_expenses['Valor'].sum())
            suggestions.append({
                'icon': '🍔',
                'title': 'Reduza Delivery',
                'description': f'Você gastou R$ {total_delivery:.2f} com delivery este mês',
                'potential_savings': total_delivery * 0.5,
                'difficulty': 'Médio'
            })
        
        return suggestions

# =========================
# INICIALIZAÇÃO DE DADOS
# =========================
def initialize_data():
    """Inicializa todos os dados do sistema"""
    
    # Sistema de gamificação
    if 'gamification' not in st.session_state:
        st.session_state.gamification = GamificationSystem()
    
    if 'transactions' not in st.session_state:
        today = datetime.now()
        transactions_data = []
        
        # Gastos fixos
        fixed_expenses = [
            {"desc": "Aluguel", "amount": -2000, "category": "Moradia", "day": 5},
            {"desc": "Internet", "amount": -120, "category": "Moradia", "day": 10},
            {"desc": "Netflix", "amount": -45, "category": "Lazer", "day": 15},
            {"desc": "Spotify", "amount": -20, "category": "Lazer", "day": 15},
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
                "Recorrente": True,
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
                "Recorrente": False,
                "Pago": True
            })
        
        st.session_state.transactions = pd.DataFrame(transactions_data)
        st.session_state.transactions['Data'] = pd.to_datetime(st.session_state.transactions['Data'])
    
    if 'banks' not in st.session_state:
        st.session_state.banks = {
            "Nubank": {"saldo": 2450.00, "cor": "#8A05BE", "icon": "💜", "limite": 5000.00, "fatura_atual": 1230.50},
            "Itaú": {"saldo": 12800.50, "cor": "#EC7000", "icon": "🧡", "limite": 10000.00, "fatura_atual": 3450.80},
            "Inter": {"saldo": 450.20, "cor": "#FF7A00", "icon": "🟠", "limite": 2000.00, "fatura_atual": 876.30},
            "Carteira": {"saldo": 200.00, "cor": "#10B981", "icon": "👛", "limite": 0, "fatura_atual": 0},
        }
    
    if 'budgets' not in st.session_state:
        st.session_state.budgets = {
            "Alimentação": 800.00,
            "Transporte": 400.00,
            "Lazer": 500.00,
            "Moradia": 2000.00,
            "Saúde": 300.00
        }
    
    if 'savings_vaults' not in st.session_state:
        st.session_state.savings_vaults = {
            "🚨 Reserva de Emergência": {"saldo": 3500.00, "meta": 12000.00, "cor": "#EF4444"},
            "✈️ Viagem dos Sonhos": {"saldo": 2200.00, "meta": 8000.00, "cor": "#3B82F6"},
            "🚗 Carro Novo": {"saldo": 5000.00, "meta": 45000.00, "cor": "#10B981"},
        }
    
    if 'achievements_list' not in st.session_state:
        st.session_state.achievements_list = [
            {"name": "Primeiro Passo", "description": "Adicionou sua primeira transação", "xp": 100, "icon": "🎯"},
            {"name": "Poupador", "description": "Economizou 20% da renda", "xp": 500, "icon": "💰"},
            {"name": "Investidor", "description": "Criou primeiro cofre", "xp": 300, "icon": "🏦"},
            {"name": "Disciplinado", "description": "7 dias consecutivos de uso", "xp": 700, "icon": "🔥"},
            {"name": "Mestre das Finanças", "description": "Atingiu nível 5", "xp": 1000, "icon": "👑"},
        ]

# =========================
# FUNÇÕES AUXILIARES
# =========================
def add_transaction(date, desc, val, cat, bank, tipo="Variável", metodo="Compra", recorrente=False):
    """Adiciona uma transação"""
    date = pd.to_datetime(date)
    new_row = pd.DataFrame({
        "Data": [date],
        "Descrição": [desc],
        "Valor": [val],
        "Categoria": [cat],
        "Tipo": [tipo],
        "Método": [metodo],
        "Banco": [bank],
        "Recorrente": [recorrente],
        "Pago": [True]
    })
    
    st.session_state.transactions = pd.concat([st.session_state.transactions, new_row], ignore_index=True)
    
    if bank in st.session_state.banks:
        st.session_state.banks[bank]["saldo"] += val
    
    # Gamificação: XP por adicionar transação
    st.session_state.gamification.add_xp(10)
    
    # Verificar conquistas
    if len(st.session_state.transactions) == 1:
        st.session_state.gamification.unlock_achievement("Primeiro Passo")

def calculate_current_balance():
    return sum(b["saldo"] for b in st.session_state.banks.values())

def get_financial_insights():
    """Obtém insights financeiros usando IA"""
    ai = FinancialAI(st.session_state.transactions, st.session_state.budgets, [])
    return ai.analyze_spending_patterns()

def calculate_daily_budget():
    """Calcula quanto pode gastar por dia (Modo Controle Total)"""
    current_balance = calculate_current_balance()
    days_left = 30 - datetime.now().day
    
    # Gastos fixos restantes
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

# Inicializar dados
initialize_data()

# =========================
# SIDEBAR PREMIUM
# =========================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=80)
    st.title("FinanceFlow Pro")
    st.caption("🤖 Assistente Financeiro IA")
    
    # Nível do usuário
    level = st.session_state.gamification.user_level
    xp_progress = st.session_state.gamification.get_level_progress()
    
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
    </div>
    """, unsafe_allow_html=True)
    
    menu = st.radio("📋 Navegação", 
                    ["🏠 Dashboard IA",
                     "📊 Controle Total",
                     "💎 Modo Pobreza/Rico",
                     "➕ Transações",
                     "🏦 Bancos",
                     "🎯 Metas & Cofres",
                     "🏆 Conquistas",
                     "📈 Relatórios",
                     "⚙️ Configurações"],
                    label_visibility="collapsed")
    
    st.divider()
    
    # Saldo rápido
    balance = calculate_current_balance()
    st.metric("💰 Saldo Total", f"R$ {balance:,.2f}")
    
    # Conquistas recentes
    if st.session_state.achievements:
        st.write("**🏆 Últimas Conquistas**")
        for ach in st.session_state.achievements[-2:]:
            st.success(f"{ach}")

# =========================
# DASHBOARD PRINCIPAL COM IA
# =========================
if menu == "🏠 Dashboard IA":
    st.title("💎 Dashboard Inteligente")
    
    # Insights da IA
    insights = get_financial_insights()
    
    if insights:
        st.subheader("🧠 Insights Financeiros")
        cols = st.columns(min(len(insights), 3))
        
        for i, insight in enumerate(insights[:3]):
            with cols[i]:
                if insight['type'] == 'warning':
                    st.markdown(f"""
                    <div class="alert-premium animate-in">
                        <h4>{insight['title']}</h4>
                        <p>{insight['message']}</p>
                        <p><strong>💡 {insight['action']}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="alert-success animate-in">
                        <h4>{insight['title']}</h4>
                        <p>{insight['message']}</p>
                        <p><strong>💡 {insight['action']}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
    
    st.write("---")
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    current_balance = calculate_current_balance()
    monthly_income = st.session_state.transactions[st.session_state.transactions['Valor'] > 0]['Valor'].sum()
    monthly_expenses = abs(st.session_state.transactions[st.session_state.transactions['Valor'] < 0]['Valor'].sum())
    
    with col1:
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">💰 Saldo Atual</div>
            <div class="metric-value-large">R$ {current_balance:,.2f}</div>
            <span style="color: {'#10B981' if current_balance > 0 else '#EF4444'}">
                {'▲' if current_balance > 0 else '▼'} 12%
            </span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        savings = monthly_income - monthly_expenses
        savings_rate = (savings / monthly_income * 100) if monthly_income > 0 else 0
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">📈 Economia</div>
            <div class="metric-value-large">R$ {savings:,.2f}</div>
            <span style="color: #10B981">{savings_rate:.1f}% da renda</span>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        ai = FinancialAI(st.session_state.transactions, st.session_state.budgets, [])
        prediction = ai.predict_future_balance(30)
        st.markdown(f"""
        <div class="premium-card">
            <div class="metric-label-premium">🔮 Previsão 30 dias</div>
            <div class="metric-value-large">R$ {prediction['projected']:,.2f}</div>
            <span style="color: {'#10B981' if prediction['projected'] > current_balance else '#F59E0B'}">
                {'▲' if prediction['projected'] > current_balance else '▼'} 
                R$ {abs(prediction['projected'] - current_balance):,.2f}
            </span>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        if prediction['days_to_zero'] != float('inf'):
            st.markdown(f"""
            <div class="premium-card">
                <div class="metric-label-premium">⚠️ Dias até zerar</div>
                <div class="metric-value-large">{prediction['days_to_zero']:.0f}</div>
                <span style="color: #EF4444">dias no ritmo atual</span>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="premium-card">
                <div class="metric-label-premium">✅ Sustentável</div>
                <div class="metric-value-large">∞</div>
                <span style="color: #10B981">Saldo crescendo</span>
            </div>
            """, unsafe_allow_html=True)
    
    st.write("---")
    
    # Gráficos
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
        st.subheader("🤖 Sugestões Inteligentes")
        ai = FinancialAI(st.session_state.transactions, st.session_state.budgets, [])
        suggestions = ai.get_smart_suggestions()
        
        for sug in suggestions[:3]:
            st.markdown(f"""
            <div class="insight-card" style="margin: 12px 0;">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <span style="font-size: 32px;">{sug['icon']}</span>
                    <div>
                        <h4>{sug['title']}</h4>
                        <p>{sug['description']}</p>
                        <p><strong>💰 Economia potencial: R$ {sug['potential_savings']:.2f}/mês</strong></p>
                        <span style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 20px;">
                            Dificuldade: {sug['difficulty']}
                        </span>
                    </div>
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
    
    # Card principal
    status_color = '#10B981' if daily['status'] == 'good' else '#F59E0B' if daily['status'] == 'warning' else '#EF4444'
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center; padding: 48px;">
        <div class="metric-label-premium">Você pode gastar hoje</div>
        <div class="metric-value-large" style="font-size: 72px; color: {status_color};">
            R$ {daily['daily_budget']:.2f}
        </div>
        <p style="color: #94A3B8; margin-top: 16px;">
            Faltam {daily['days_left']} dias para o fim do mês<br/>
            Saldo disponível após gastos fixos: R$ {daily['available']:.2f}
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    
    # Detalhamento
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Detalhamento")
        
        # Gastos fixos futuros
        future_fixed = st.session_state.transactions[
            (st.session_state.transactions['Data'] > datetime.now()) &
            (st.session_state.transactions['Tipo'] == 'Fixo')
        ]
        
        if not future_fixed.empty:
            st.write("**Próximos gastos fixos:**")
            for _, trans in future_fixed.head(5).iterrows():
                st.write(f"📅 {trans['Data'].strftime('%d/%m')} - {trans['Descrição']}: R$ {abs(trans['Valor']):.2f}")
    
    with col2:
        st.subheader("💡 Recomendações")
        
        if daily['daily_budget'] < 50:
            st.warning("⚠️ Orçamento diário está baixo. Evite gastos não essenciais.")
        elif daily['daily_budget'] > 200:
            st.success("✅ Você tem uma boa margem diária. Considere investir o excedente.")
        
        st.info("""
        **Dicas para manter o controle:**
        - Anote todos os gastos imediatamente
        - Evite compras por impulso
        - Use o arredondamento automático para economizar
        """)

# =========================
# MODO POBREZA/RICO
# =========================
elif menu == "💎 Modo Pobreza/Rico":
    st.title("💎 Simulador de Impacto Financeiro")
    st.caption("Veja como pequenas mudanças impactam seu futuro")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="mode-card mode-poor">
            <h2 style="color: white;">🔴 Modo Atual</h2>
            <p style="color: rgba(255,255,255,0.9);">Seus gastos atuais</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Gastos atuais
        monthly_expenses = abs(st.session_state.transactions[st.session_state.transactions['Valor'] < 0]['Valor'].sum())
        monthly_income = st.session_state.transactions[st.session_state.transactions['Valor'] > 0]['Valor'].sum()
        
        st.metric("Gasto Mensal Atual", f"R$ {monthly_expenses:.2f}")
        st.metric("Economia Mensal", f"R$ {monthly_income - monthly_expenses:.2f}")
    
    with col2:
        st.markdown("""
        <div class="mode-card mode-rich">
            <h2 style="color: white;">🟢 Modo Otimizado</h2>
            <p style="color: rgba(255,255,255,0.9);">Com pequenas mudanças</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sugestões de corte
        st.write("**Quanto pode economizar cortando:**")
        
        cut_delivery = st.slider("Delivery (reduzir 50%)", 0, 100, 50, key="cut_delivery")
        cut_subscriptions = st.slider("Assinaturas (cancelar algumas)", 0, 100, 30, key="cut_subs")
        cut_impulse = st.slider("Compras por impulso", 0, 100, 70, key="cut_impulse")
        
        # Cálculo de economia
        delivery_expense = abs(st.session_state.transactions[
            (st.session_state.transactions['Descrição'].str.contains('iFood|Uber|Rappi', case=False, na=False)) &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        subscription_expense = abs(st.session_state.transactions[
            (st.session_state.transactions['Método'] == 'Assinatura') &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        total_savings = (delivery_expense * cut_delivery / 100) + \
                       (subscription_expense * cut_subscriptions / 100) + \
                       (monthly_expenses * 0.1 * cut_impulse / 100)
        
        new_expenses = monthly_expenses - total_savings
        new_savings = monthly_income - new_expenses
        
        st.metric("Novo Gasto Mensal", f"R$ {new_expenses:.2f}", 
                 delta=f"-R$ {total_savings:.2f}")
        st.metric("Nova Economia", f"R$ {new_savings:.2f}",
                 delta=f"+R$ {total_savings:.2f}")
    
    st.write("---")
    
    # Projeção de longo prazo
    st.subheader("📈 Projeção de Longo Prazo")
    
    months = st.slider("Meses de projeção", 6, 60, 12)
    
    current_savings = monthly_income - monthly_expenses
    optimized_savings = new_savings
    
    current_projection = [current_savings * i for i in range(months + 1)]
    optimized_projection = [optimized_savings * i for i in range(months + 1)]
    
    df_projection = pd.DataFrame({
        'Mês': range(months + 1),
        'Modo Atual': current_projection,
        'Modo Otimizado': optimized_projection
    })
    
    fig = px.line(df_projection, x='Mês', y=['Modo Atual', 'Modo Otimizado'],
                  title='Acumulado nos Próximos Meses',
                  template='plotly_dark',
                  color_discrete_map={'Modo Atual': '#EF4444', 'Modo Otimizado': '#10B981'})
    st.plotly_chart(fig, use_container_width=True)
    
    # Impacto total
    difference = optimized_projection[-1] - current_projection[-1]
    
    st.markdown(f"""
    <div class="insight-card">
        <h2>🚀 Impacto Total em {months} meses</h2>
        <p style="font-size: 48px; font-weight: 800;">R$ {difference:,.2f}</p>
        <p>Fazendo pequenas mudanças hoje, você terá <strong>R$ {difference:,.2f}</strong> a mais!</p>
    </div>
    """, unsafe_allow_html=True)

# =========================
# TRANSAÇÕES
# =========================
elif menu == "➕ Transações":
    st.title("➕ Transações")
    
    tab1, tab2, tab3 = st.tabs(["✨ Nova", "📋 Lista", "🔄 Recorrentes"])
    
    with tab1:
        with st.form("quick_transaction"):
            st.subheader("Adicionar em 2 cliques")
            
            # Modo rápido
            quick_mode = st.radio("Modo", ["🚀 Rápido", "📝 Detalhado"], horizontal=True)
            
            if quick_mode == "🚀 Rápido":
                col1, col2 = st.columns(2)
                with col1:
                    desc = st.text_input("O quê?", placeholder="Ex: Café, Uber, Salário")
                    val = st.number_input("Valor", value=0.0, step=0.01)
                with col2:
                    cat = st.selectbox("Categoria", ["Alimentação", "Transporte", "Lazer", "Moradia", "Saúde", "Receita"])
                    bank = st.selectbox("Banco", list(st.session_state.banks.keys()))
            else:
                col1, col2 = st.columns(2)
                with col1:
                    date = st.date_input("Data", datetime.now())
                    desc = st.text_input("Descrição")
                    val = st.number_input("Valor", value=0.0, step=0.01)
                    cat = st.selectbox("Categoria", ["Alimentação", "Transporte", "Lazer", "Moradia", "Saúde", "Receita", "Outros"])
                with col2:
                    bank = st.selectbox("Banco", list(st.session_state.banks.keys()))
                    tipo = st.selectbox("Tipo", ["Variável", "Fixo"])
                    metodo = st.selectbox("Método", ["Pix", "Cartão", "Dinheiro", "Débito Automático"])
            
            if st.form_submit_button("💾 Salvar", use_container_width=True):
                if desc and val != 0:
                    add_transaction(datetime.now(), desc, val, cat, bank)
                    st.success("✅ Transação salva!")
                    st.balloons()
                    st.rerun()
    
    with tab2:
        st.subheader("📋 Todas as Transações")
        
        # Filtros rápidos
        col1, col2, col3 = st.columns(3)
        with col1:
            show_pending = st.checkbox("Mostrar apenas pendentes")
        with col2:
            filter_category = st.selectbox("Filtrar categoria", ["Todas"] + list(st.session_state.transactions['Categoria'].unique()))
        with col3:
            filter_bank = st.selectbox("Filtrar banco", ["Todos"] + list(st.session_state.banks.keys()))
        
        df_display = st.session_state.transactions.copy()
        
        if show_pending:
            df_display = df_display[df_display['Pago'] == False]
        if filter_category != "Todas":
            df_display = df_display[df_display['Categoria'] == filter_category]
        if filter_bank != "Todos":
            df_display = df_display[df_display['Banco'] == filter_bank]
        
        st.dataframe(df_display.sort_values('Data', ascending=False), use_container_width=True)

# =========================
# BANCOS
# =========================
elif menu == "🏦 Bancos":
    st.title("🏦 Meus Bancos")
    
    total_balance = calculate_current_balance()
    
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
                <p>💳 Fatura: R$ {info.get('fatura_atual', 0):,.2f}</p>
            </div>
            """, unsafe_allow_html=True)

# =========================
# METAS & COFRES
# =========================
elif menu == "🎯 Metas & Cofres":
    st.title("🎯 Metas e Cofres")
    
    total_saved = sum(v["saldo"] for v in st.session_state.savings_vaults.values())
    total_goals = sum(v["meta"] for v in st.session_state.savings_vaults.values())
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center; margin-bottom: 24px;">
        <h2>Progresso Total</h2>
        <div class="metric-value-large">R$ {total_saved:,.2f}</div>
        <p>de R$ {total_goals:,.2f}</p>
        <div style="background: #334155; height: 12px; border-radius: 6px; margin: 16px 0;">
            <div style="background: linear-gradient(90deg, #7C3AED 0%, #A78BFA 100%); 
                        width: {(total_saved/total_goals*100) if total_goals > 0 else 0}%; 
                        height: 100%; border-radius: 6px;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    cols = st.columns(min(len(st.session_state.savings_vaults), 3))
    
    for i, (name, data) in enumerate(st.session_state.savings_vaults.items()):
        with cols[i % 3]:
            progress = (data["saldo"] / data["meta"]) * 100 if data["meta"] > 0 else 0
            
            st.markdown(f"""
            <div class="premium-card" style="border-top: 4px solid {data['cor']};">
                <h3>{name}</h3>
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
    
    level = st.session_state.gamification.user_level
    xp = st.session_state.user_xp
    xp_next = level * 1000
    
    st.markdown(f"""
    <div class="premium-card" style="text-align: center;">
        <div class="level-badge" style="font-size: 24px; padding: 16px 32px;">
            Nível {level}
        </div>
        <div style="margin: 24px 0;">
            <p>Progresso para Nível {level + 1}</p>
            <div style="background: #334155; height: 16px; border-radius: 8px;">
                <div style="background: linear-gradient(90deg, #7C3AED 0%, #A78BFA 100%); 
                            width: {st.session_state.gamification.get_level_progress()}%; 
                            height: 100%; border-radius: 8px;"></div>
            </div>
            <p style="margin-top: 8px;">{xp} / {xp_next} XP</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    st.subheader("🏅 Conquistas Desbloqueadas")
    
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
# RELATÓRIOS
# =========================
elif menu == "📈 Relatórios":
    st.title("📈 Relatórios e Análises")
    
    tab1, tab2, tab3 = st.tabs(["📊 Visão Geral", "📉 Análises", "📤 Exportar"])
    
    with tab1:
        st.subheader("Visão Geral do Mês")
        
        # Comparação mês anterior
        current_month = datetime.now().month
        last_month = current_month - 1 if current_month > 1 else 12
        
        current_expenses = abs(st.session_state.transactions[
            (st.session_state.transactions['Data'].dt.month == current_month) &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        last_expenses = abs(st.session_state.transactions[
            (st.session_state.transactions['Data'].dt.month == last_month) &
            (st.session_state.transactions['Valor'] < 0)
        ]['Valor'].sum())
        
        variation = ((current_expenses - last_expenses) / last_expenses * 100) if last_expenses > 0 else 0
        
        st.metric("Gastos este mês", f"R$ {current_expenses:.2f}", 
                 delta=f"{variation:.1f}% vs mês anterior")
    
    with tab2:
        st.subheader("Análise de Tendências")
        
        # Gastos por dia da semana
        df = st.session_state.transactions.copy()
        df['Dia_Semana'] = df['Data'].dt.day_name()
        
        weekday_expenses = df[df['Valor'] < 0].groupby('Dia_Semana')['Valor'].sum().abs()
        
        fig = px.bar(x=weekday_expenses.index, y=weekday_expenses.values,
                    title="Gastos por Dia da Semana",
                    template='plotly_dark')
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Exportar Dados")
        
        export_format = st.selectbox("Formato", ["CSV", "Excel", "PDF"])
        
        if st.button("📥 Exportar Relatório", use_container_width=True):
            csv = st.session_state.transactions.to_csv(index=False)
            st.download_button(
                "📥 Download",
                csv,
                f"financeflow_relatorio_{datetime.now().strftime('%Y%m%d')}.csv",
                "text/csv"
            )

# =========================
# CONFIGURAÇÕES
# =========================
elif menu == "⚙️ Configurações":
    st.title("⚙️ Configurações")
    
    tab1, tab2, tab3 = st.tabs(["🎨 Aparência", "💾 Dados", "ℹ️ Sobre"])
    
    with tab1:
        st.subheader("Personalização")
        theme = st.selectbox("Tema", ["Dark (Padrão)", "Light", "Sistema"])
        animations = st.checkbox("Animações", value=True)
    
    with tab2:
        st.subheader("Gerenciar Dados")
        
        if st.button("💾 Criar Backup"):
            data = {
                'transactions': st.session_state.transactions.to_dict('records'),
                'banks': st.session_state.banks,
                'budgets': st.session_state.budgets,
                'vaults': st.session_state.savings_vaults,
                'gamification': {
                    'level': st.session_state.user_level,
                    'xp': st.session_state.user_xp,
                    'achievements': st.session_state.achievements
                }
            }
            backup_json = json.dumps(data, default=str, indent=2)
            st.download_button("📥 Baixar Backup", backup_json, f"backup_{datetime.now().strftime('%Y%m%d')}.json")
        
        if st.button("🔄 Resetar Dados", type="primary"):
            confirm = st.text_input("Digite 'CONFIRMAR' para resetar:")
            if confirm == "CONFIRMAR":
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.success("Dados resetados!")
                st.rerun()
    
    with tab3:
        st.markdown("""
        # 💎 FinanceFlow Pro v5.0
        
        **O Assistente Financeiro Mais Completo**
        
        ### 🧠 Inteligência Artificial
        - Análise automática de gastos
        - Previsão de saldo futuro
        - Sugestões personalizadas
        
        ### 🎮 Gamificação
        - Sistema de níveis
        - Conquistas desbloqueáveis
        - Progresso visual
        
        ### 💎 Modo Pobreza/Rico
        - Simulação de impacto
        - Projeções de longo prazo
        
        ### 📊 Controle Total
        - Orçamento diário
        - Alertas inteligentes
        
        ---
        **Transforme sua vida financeira!**
        """)

st.write("---")
st.caption("💎 FinanceFlow Pro v5.0 - O Assistente Financeiro com Inteligência Artificial")