import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# --- 1. CONFIGURAÇÃO E ESTILO ---
st.set_page_config(page_title="Corinthians Analytics", page_icon="🦅", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    div[data-testid="stMetric"] {
        background-color: #262730; border: 1px solid #4C4C4C;
        padding: 15px; border-radius: 10px; color: white;
    }
    h1, h2, h3, h4 { color: #D4AF37 !important; }
</style>
""", unsafe_allow_html=True)

# --- 2. FUNÇÃO MÁGICA: GERADOR DE COORDENADAS DO CAMPO ---
# Essa função transforma o nome do setor ( ex: "Norte") em uma posição X, Y no campo
# Substitua a função antiga por esta versão melhorada
def gerar_coordenadas(setor):
    try:
        setor = str(setor).strip().lower()
        
        # Norte (Gaviões) - Atrás do gol esquerdo, mas espalhado na área
        if "norte" in setor:
            return np.random.uniform(5, 20), np.random.uniform(25, 75)
            
        # Sul (Visitante) - Atrás do gol direito
        elif "sul" in setor:
            return np.random.uniform(80, 95), np.random.uniform(25, 75)
            
        # Leste (Lateral de baixo) - Espalha bem pelo comprimento
        elif "leste" in setor:
            return np.random.uniform(20, 80), np.random.uniform(5, 30)
            
        # Oeste (Lateral de cima) - Espalha bem pelo comprimento
        elif "oeste" in setor:
            return np.random.uniform(20, 80), np.random.uniform(70, 95)
            
        # Se não souber, joga no meio (centro do campo)
        else:
            return np.random.uniform(40, 60), np.random.uniform(40, 60)
    except:
        return 50, 50

# --- 3. CARREGAMENTO DE DADOS ---
@st.cache_data
def carregar_dados():
    try:
        # Certifique-se que o nome do CSV está correto
        return pd.read_csv("Base_Mestra_Corinthians_Atualizada.csv", encoding='latin1')
    except: return None

df = carregar_dados()
if df is None: st.stop()

# --- 4. BARRA LATERAL ---
# --- 4. BARRA LATERAL (COM OS 3 FILTROS AGORA) ---
# --- 4. BARRA LATERAL (Com Proteção de Erros) ---
with st.sidebar:
    st.header("Filtros da Fiel")
    
    # 1. Filtro de Ano
    anos = sorted(df['ANO'].unique(), reverse=True)
    ano_sel = st.selectbox("Ano:", ["Todos"] + list(anos))
    
    # 2. Filtro de Campeonato (Com verificação de nome de coluna)
    # O Python vai checar se o nome é 'CAMPEONATO_x' ou 'CAMPEONATO'
    col_camp = 'CAMPEONATO_x' if 'CAMPEONATO_x' in df.columns else 'CAMPEONATO'
    
    lista_camps = df[col_camp].unique().tolist()
    camps_sel = st.multiselect("Campeonato:", lista_camps, default=lista_camps)
    
    # 3. Filtro de Rival
    times = sorted(df['ADVERSÁRIO_x'].unique())
    time_sel = st.selectbox("Rival:", ["Todos"] + list(times))

# --- APLICAÇÃO DOS FILTROS ---
df_filt = df.copy()

if ano_sel != "Todos":
    df_filt = df_filt[df_filt['ANO'] == ano_sel]

if time_sel != "Todos":
    df_filt = df_filt[df_filt['ADVERSÁRIO_x'] == time_sel]

# Filtro de Campeonato usando a coluna correta que descobrimos acima
if camps_sel: # Só filtra se tiver algo selecionado
    df_filt = df_filt[df_filt[col_camp].isin(camps_sel)]

# --- 5. CABEÇALHO E KPIs (O TOPO QUE SUMIU!) ---
st.title("🦅 Corinthians Analytics")
st.markdown("---")

# Se o filtro zerar tudo, evitamos erro de divisão por zero
if not df_filt.empty:
    total_gols = len(df_filt)
    jogos_real = df_filt['JOGO'].nunique()
    media_gols = total_gols / jogos_real if jogos_real > 0 else 0
    artilheiro_top = df_filt['JOGADOR_x'].mode()[0]
else:
    total_gols, jogos_real, media_gols = 0, 0, 0
    artilheiro_top = "-"

c1, c2, c3, c4 = st.columns(4)
c1.metric("Gols Marcados", total_gols, "⚽")
c2.metric("Jogos Realizados", jogos_real, "🏟️")
c3.metric("Média de Gols", f"{media_gols:.2f}", "📈")
c4.metric("Artilheiro", artilheiro_top, "👑")

st.markdown("---")

col_esq, col_dir = st.columns(2)

with col_esq:
    st.subheader("👤 Perfil do Artilheiro")
    lista_jogadores = sorted(df_filt['JOGADOR_x'].unique())
    jogador_esc = st.selectbox("Selecione:", lista_jogadores[:30])
    df_player = df_filt[df_filt['JOGADOR_x'] == jogador_esc].copy()
    
    gols_p = len(df_player)
    vitima = df_player['ADVERSÁRIO_x'].mode()[0] if not df_player.empty else "-"
    setor = df_player['SETOR_x'].astype(str).str.strip().mode()[0] if not df_player.empty else "-"

    # Card HTML Style FIFA
    st.markdown(f"""<div style="background-color:#1E1E1E;border:2px solid #D4AF37;border-radius:15px;padding:20px;text-align:center;"><h2 style="margin:0;color:white;">{jogador_esc}</h2><h1 style="font-size:70px;color:#D4AF37;margin:10px 0;">{gols_p}</h1><p style="color:white;">GOLS NA ARENA</p><hr style="border-color:#444;"><div style="display:flex;justify-content:space-around;"><div><h4 style="margin:0;">VÍTIMA</h4><p>{vitima}</p></div><div><h4 style="margin:0;">SETOR FAV.</h4><p>{setor}</p></div></div></div>""", unsafe_allow_html=True)

with col_dir: # ou col_direita, dependendo de como está no seu código
    st.subheader(f"🔥 Mapa de Calor: {jogador_esc}")
    
    if not df_player.empty:
        # 1. Gerar coordenadas
        coords = df_player['SETOR_x'].apply(gerar_coordenadas)
        df_player['pos_x'] = [c[0] for c in coords]
        df_player['pos_y'] = [c[1] for c in coords]
        
        fig = go.Figure()

        # CAMADA 1: O CALOR (Manchas grandes e vermelhas)
        # O segredo é a opacidade (0.4) e o tamanho (45)
        fig.add_trace(go.Scatter(
            x=df_player['pos_x'], 
            y=df_player['pos_y'],
            mode='markers',
            name='Zona de Calor',
            marker=dict(
                color='red', 
                size=45,       # Tamanho da "mancha"
                opacity=0.4,   # Transparência (sobreposição cria o calor)
                line=dict(width=0)
            ),
            hoverinfo='none'
        ))

        # CAMADA 2: O NÚCLEO (Pontinhos amarelos no centro)
        fig.add_trace(go.Scatter(
            x=df_player['pos_x'], 
            y=df_player['pos_y'],
            mode='markers',
            name='Gols Exatos',
            marker=dict(
                color='yellow', 
                size=10, 
                opacity=0.8,
                line=dict(color='black', width=1)
            ),
            hovertemplate="Setor: %{text}<extra></extra>",
            text=df_player['SETOR_x']
        ))

        # DESENHANDO O CAMPO (linhas brancas sobre fundo verde)
        fig.update_layout(
            plot_bgcolor='#2E8B57', # Verde gramado bonito
            xaxis=dict(range=[0, 100], showgrid=False, visible=False, fixedrange=True),
            yaxis=dict(range=[0, 100], showgrid=False, visible=False, fixedrange=True),
            margin=dict(l=10, r=10, t=10, b=10),
            height=450,
            showlegend=False,
            shapes=[
                # Linhas principais
                dict(type="rect", x0=0, y0=0, x1=100, y1=100, line=dict(color="white", width=2)),
                dict(type="line", x0=50, y0=0, x1=50, y1=100, line=dict(color="white", width=2)),
                dict(type="circle", x0=40, y0=40, x1=60, y1=60, line=dict(color="white", width=2)),
                # Áreas
                dict(type="rect", x0=0, y0=25, x1=15, y1=75, line=dict(color="white", width=2)),
                dict(type="rect", x0=85, y0=25, x1=100, y1=75, line=dict(color="white", width=2)),
                # Gols (pequenos retângulos nas pontas)
                dict(type="rect", x0=-2, y0=45, x1=0, y1=55, line=dict(color="white", width=2)),
                dict(type="rect", x0=100, y0=45, x1=102, y1=55, line=dict(color="white", width=2)),
            ]
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Jogador sem gols no período.")

        # --- 8. ANÁLISE DE MINUTOS FATAIS (O NOVO BLOCO) ---
st.markdown("---")
col_fat1, col_fat2 = st.columns([1, 2])

with col_fat1:
    st.subheader("⏱️ Minutos Fatais")
    st.markdown("""
    **Entenda os conceitos:**
    * ⚡ **Gol Relâmpago:** Marcado nos primeiros 15 min.
    * 🛡️ **Gol Salvador:** Empate nos últimos 10 min.
    * 💎 **Gol da Vitória:** Virada ou vitória no fim (75'+).
    * 🏗️ **Construção:** Gols durante o controle do jogo.
    """)

with col_fat2:
    st.subheader("📊 Quando o Corinthians decide?")
    
    # Agrupando os dados pela coluna que criamos
    # Se der erro de coluna não encontrada, verifique se no KPI.py o nome ficou 'Minuto_fatal' ou 'Tipo_de_Gol'
    coluna_analise = 'Minuto_fatal' # ou 'Tipo_de_Gol'
    
    if coluna_analise in df_filt.columns:
        contagem_minutos = df_filt[coluna_analise].value_counts().reset_index()
        contagem_minutos.columns = ['Tipo', 'Quantidade']
        
        fig_fatal = px.bar(contagem_minutos, 
                           x='Quantidade', 
                           y='Tipo', 
                           orientation='h', # Barras deitadas
                           text='Quantidade',
                           color='Tipo',
                           color_discrete_sequence=px.colors.qualitative.Pastel) # Cores bonitas
        
        fig_fatal.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            showlegend=False,
            xaxis=dict(showgrid=False),
            yaxis=dict(categoryorder='total ascending') # Ordena do maior para o menor
        )
        st.plotly_chart(fig_fatal, use_container_width=True)
    else:
        st.error(f"A coluna '{coluna_analise}' não foi encontrada na base. Verifique o script KPI.py")