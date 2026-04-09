from django.shortcuts import render
import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio

def home(request):
    context = {}
    if request.method == 'POST' and request.FILES.get('csv_file'):
        try:
            # 1. Chargement et Nettoyage
            df = pd.read_csv(request.FILES['csv_file'])
            df_numeric = df.select_dtypes(include=[np.number])
            
            if df_numeric.empty:
                context['error'] = "Le fichier doit contenir des données numériques pour l'ACP."
                return render(request, 'predictor/index.html', context)

            # 2. Standardisation
            scaler = StandardScaler()
            data_scaled = scaler.fit_transform(df_numeric)

            # 3. Calcul ACP
            pca = PCA(n_components=2)
            components = pca.fit_transform(data_scaled)
            
            # --- Graphique 1 : Individus INTERACTIF ---
            df_pca = pd.DataFrame(data=components, columns=['Axe 1', 'Axe 2'])
            df_pca = pd.concat([df_pca, df.reset_index(drop=True)], axis=1)

            fig_pca = px.scatter(df_pca, x='Axe 1', y='Axe 2', 
                               hover_data=df.columns, 
                               title="Carte des Individus (Interactif)",
                               template="plotly_white",
                               color_discrete_sequence=['#4e73df'])
            context['graph_pca'] = pio.to_html(fig_pca, full_html=False)

            # --- Graphique 2 : Cercle des Corrélations INTERACTIF ---
            fig_circle = go.Figure()
            fig_circle.add_shape(type="circle", x0=-1, y0=-1, x1=1, y1=1, line_color="#4e73df", line_dash="dash")
            
            for i, col in enumerate(df_numeric.columns):
                fig_circle.add_trace(go.Scatter(
                    x=[0, pca.components_[0, i]], y=[0, pca.components_[1, i]],
                    mode='lines+markers+text',
                    name=col,
                    text=["", col],
                    textposition="top center",
                    line=dict(color='#e74a3b', width=2),
                    marker=dict(size=[0, 10], symbol="arrow-bar-up")
                ))

            fig_circle.update_layout(showlegend=False, xaxis=dict(range=[-1.2, 1.2]), yaxis=dict(range=[-1.2, 1.2]),
                                   width=450, height=450, template="plotly_white", title="Cercle des Corrélations")
            context['graph_circle'] = pio.to_html(fig_circle, full_html=False)

            # --- CALCUL DES TOP CORRÉLATIONS (KPIs) ---
            corr_matrix = df_numeric.corr().unstack().sort_values(ascending=False)
            top_corr = corr_matrix[corr_matrix < 1].head(6)
            
            correlations_list = []
            for (var1, var2), val in top_corr.items():
                correlations_list.append({'v1': var1, 'v2': var2, 'val': f"{val:.2f}"})
            
            # 4. Envoi des données au contexte
            context['top_correlations'] = correlations_list
            context['variance_totale'] = np.sum(pca.explained_variance_ratio_) * 100
            context['data_preview'] = df.head(5).to_html(classes='table table-striped table-hover mt-3', index=False)
            context['desc_pca'] = f"L'Axe 1 explique {pca.explained_variance_ratio_[0]*100:.1f}% de la variance totale."
            context['desc_circle'] = "Les flèches pointant dans la même direction indiquent des variables corrélées positivement."

        except Exception as e:
            context['error'] = f"Erreur technique : {str(e)}"
            
    return render(request, 'predictor/index.html', context)