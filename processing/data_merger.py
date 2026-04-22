import pandas as pd
import io

class FinanceDataMerger:
    """
    Classe responsável por ler, padronizar e unificar bases de dados financeiras
    vindas de repositórios/sistemas diferentes.
    """
    
    def __init__(self):
        # Dicionário de mapeamento: "Nomes possíveis na planilha" -> "Nome Padrão no App"
        self.column_mapping = {
            'data': 'Data', 'data da transacao': 'Data', 'date': 'Data', 'dia': 'Data',
            'valor': 'Valor', 'amount': 'Valor', 'preco': 'Valor', 'quantia': 'Valor',
            'descricao': 'Descrição', 'historico': 'Descrição', 'description': 'Descrição', 'detalhes': 'Descrição',
            'categoria': 'Categoria', 'grupo': 'Categoria', 'category': 'Categoria',
            'tipo': 'Tipo' # Ex: Receita ou Despesa
        }

    def _read_file(self, uploaded_file) -> pd.DataFrame:
        """Lê o arquivo dependendo da sua extensão (CSV ou Excel)"""
        try:
            if uploaded_file.name.endswith('.csv'):
                # Tenta ler com separador vírgula, se falhar, tenta ponto e vírgula
                try:
                    return pd.read_csv(uploaded_file)
                except:
                    uploaded_file.seek(0)
                    return pd.read_csv(uploaded_file, sep=';')
            elif uploaded_file.name.endswith(('.xls', '.xlsx')):
                return pd.read_excel(uploaded_file)
            else:
                return pd.DataFrame()
        except Exception as e:
            raise ValueError(f"Erro ao ler o arquivo {uploaded_file.name}: {e}")

    def _standardize_dataframe(self, df: pd.DataFrame, source_name: str) -> pd.DataFrame:
        """Padroniza os nomes das colunas e os tipos de dados"""
        # 1. Coloca os nomes das colunas em minúsculo e sem acentos para facilitar o match
        df.columns = df.columns.str.lower().str.replace('ç', 'c').str.replace('ã', 'a')
        
        # 2. Renomeia as colunas baseado no nosso dicionário
        df = df.rename(columns=self.column_mapping)
        
        # 3. Garante que existam as colunas mínimas (mesmo que vazias)
        colunas_esperadas = ['Data', 'Descrição', 'Valor', 'Categoria']
        for col in colunas_esperadas:
            if col not in df.columns:
                df[col] = "Não Informado" if col != 'Valor' else 0.0

        # 4. Mantém apenas as colunas mapeadas e adiciona a origem
        df = df[colunas_esperadas].copy()
        df['Origem'] = source_name
        
        return df

    def merge_files(self, file1, file2) -> pd.DataFrame:
        """Pipeline principal: Lê, padroniza, junta e remove duplicatas"""
        
        # Lê os arquivos
        df1 = self._read_file(file1)
        df2 = self._read_file(file2)
        
        # Padroniza
        df1_clean = self._standardize_dataframe(df1, source_name="Planilha 1 (Vertex)")
        df2_clean = self._standardize_dataframe(df2, source_name="Planilha 2 (Finances)")
        
        # Junta os dois DataFrames
        df_merged = pd.concat([df1_clean, df2_clean], ignore_index=True)
        
        # Converte a coluna Data para o tipo DateTime (para podermos ordenar)
        df_merged['Data'] = pd.to_datetime(df_merged['Data'], errors='coerce')
        
        # Limpeza de Valores (remove R$, espaços e converte para número)
        if df_merged['Valor'].dtype == 'object':
            df_merged['Valor'] = df_merged['Valor'].astype(str).str.replace('R$', '', regex=False)
            df_merged['Valor'] = df_merged['Valor'].str.replace('.', '', regex=False).str.replace(',', '.')
        df_merged['Valor'] = pd.to_numeric(df_merged['Valor'], errors='coerce').fillna(0.0)

        # Remove transações exatamente iguais (mesma Data, Descrição e Valor)
        tamanho_antes = len(df_merged)
        df_merged = df_merged.drop_duplicates(subset=['Data', 'Descrição', 'Valor'], keep='first')
        linhas_removidas = tamanho_antes - len(df_merged)
        
        # Ordena da transação mais recente para a mais antiga
        df_merged = df_merged.sort_values(by='Data', ascending=False).reset_index(drop=True)
        
        # Formata a data de volta para o padrão brasileiro de exibição
        df_merged['Data'] = df_merged['Data'].dt.strftime('%d/%m/%Y')
        
        return df_merged, linhas_removidas