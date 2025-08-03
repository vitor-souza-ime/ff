import networkx as nx
import matplotlib.pyplot as plt

# Criar grafo dirigido
G = nx.DiGraph()

# Definir arestas (de, para, capacidade em MW)
edges = [
    ('Usina', 'Subestação A', 100),
    ('Usina', 'Subestação B', 50),
    ('Subestação A', 'Subestação C', 50),
    ('Subestação B', 'Subestação C', 50),
    ('Subestação A', 'Cidade', 30),
    ('Subestação C', 'Cidade', 70)
]

# Adicionar arestas com capacidade
for u, v, cap in edges:
    G.add_edge(u, v, capacity=cap)

# Calcular fluxo máximo usando Ford-Fulkerson
flow_value, flow_dict = nx.maximum_flow(G, 'Usina', 'Cidade')

# Mostrar valor total do fluxo
print(f"Fluxo máximo de potência da Usina até a Cidade: {flow_value} MW")

# Preparar visualização
pos = nx.spring_layout(G, seed=42)

# Gera rótulos do tipo "fluxo/capacidade"
edge_labels = {}
edge_colors = []
edge_widths = []
for u, v, data in G.edges(data=True):
    fluxo = flow_dict[u][v]
    capacidade = data['capacity']
    edge_labels[(u, v)] = f"{fluxo}/{capacidade} MW"

    # Destacar arestas com fluxo diferente de zero
    if fluxo > 0:
        edge_colors.append('red')
        edge_widths.append(3.5)
    else:
        edge_colors.append('black')
        edge_widths.append(1.5)

# Criar figura
plt.figure(figsize=(10, 6))
nx.draw(
    G, pos, with_labels=True, node_color='lightblue', node_size=2000,
    font_size=12, edge_color=edge_colors, width=edge_widths, arrows=True
)
nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels, font_color='red', label_pos=0.6, font_size=9
)

plt.title("Fluxo Máximo de Potência na Rede Elétrica (Ford-Fulkerson)")
plt.axis('off')
plt.tight_layout()
plt.show()
