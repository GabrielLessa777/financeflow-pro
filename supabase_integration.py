import streamlit as st
import pandas as pd
from datetime import datetime
from supabase import create_client, Client

def init_supabase():
    """Inicializa cliente Supabase"""
    try:
        url = st.secrets.get("SUPABASE_URL", "")
        key = st.secrets.get("SUPABASE_KEY", "")
        
        if not url or not key:
            return None
        
        return create_client(url, key)
    except Exception as e:
        return None

def check_login():
    """Verifica se usuário está logado"""
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
        st.session_state.user = None

def login_screen():
    """Tela de login/cadastro"""
    st.title("🔐 FinanceFlow Pro")
    st.markdown("### Acesse sua conta")
    
    tab1, tab2 = st.tabs(["📧 Login", "✨ Cadastro"])
    
    with tab1:
        email = st.text_input("Email", key="login_email", placeholder="seu@email.com")
        password = st.text_input("Senha", type="password", key="login_password", placeholder="••••••••")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            if st.button("🔓 Entrar", use_container_width=True):
                supabase = init_supabase()
                if supabase:
                    try:
                        response = supabase.auth.sign_in_with_password({
                            "email": email,
                            "password": password
                        })
                        st.session_state.user = response.user
                        st.session_state.logged_in = True
                        st.success("✅ Login realizado!")
                        st.rerun()
                    except Exception as e:
                        st.error("❌ Email ou senha incorretos")
    
    with tab2:
        new_email = st.text_input("Email", key="register_email", placeholder="seu@email.com")
        new_password = st.text_input("Senha", type="password", key="register_password", placeholder="Mínimo 6 caracteres")
        new_name = st.text_input("Nome", key="register_name", placeholder="Seu nome")
        
        if st.button("📝 Criar Conta", use_container_width=True):
            supabase = init_supabase()
            if supabase:
                try:
                    response = supabase.auth.sign_up({
                        "email": new_email,
                        "password": new_password,
                        "options": {"data": {"name": new_name}}
                    })
                    st.success("✅ Conta criada! Você já pode fazer login.")
                    st.info("📧 Verifique seu email para confirmar.")
                except Exception as e:
                    st.error("❌ Email já cadastrado ou senha muito fraca")

def sync_data():
    """Sincroniza dados com Supabase"""
    supabase = init_supabase()
    if not supabase or not st.session_state.get('logged_in'):
        return
    
    user_id = st.session_state.user.id
    
    try:
        # Sincronizar bancos
        for name, data in st.session_state.banks.items():
            supabase.table('banks').upsert({
                'user_id': user_id,
                'name': name,
                'balance': data['saldo'],
                'color': data.get('cor', '#7C3AED'),
                'icon': data.get('icon', '🏦')
            }).execute()
        
        # Sincronizar progresso
        supabase.table('user_progress').upsert({
            'user_id': user_id,
            'level': st.session_state.get('user_level', 1),
            'xp': st.session_state.get('user_xp', 0),
            'streak_days': st.session_state.get('streak_days', 0),
            'last_login': datetime.now().date().isoformat()
        }).execute()
        
        return True
    except Exception as e:
        return False

def logout_button():
    """Botão de logout"""
    if st.sidebar.button("🚪 Sair", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user = None
        st.rerun()