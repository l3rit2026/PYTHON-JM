import networkx as nx
import matplotlib.pyplot as plt

#creation un graphe non orient avec des poids
G=nx.Graph()
G.add_weighted_edges_from([
    ('A','B',2),
    ('A','C',1),
    ('B','C',2),
    ('B','E',3),
    ('B','D',1),
    ('C','E',3),
    ('C','D',4),
    ('C','F',5),
    ('D','E',3),
    ('D','G',5),
    ('E','F',1),
    ('F','G',2)
   
    ])

#Positionner les noeuds
pos=nx.spring_layout(G,seed=42)

#Dessinner le graphe
nx.draw(G,pos,with_labels=True,font_weight='bold')

#Ajouter  les labels des poids aux aretes

labels=nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos,edge_labels=labels)

#on affiche le graphe
plt.show()

#Recherche du plus petit court chemin
#Algorithme de DIJKSTRA
leplus_court_chemin=nx.dijkstra_path(G, source='A', target='G')

print("Le plus court chemin de A vers G est : ", leplus_court_chemin)

#Dessinner le graphe en mettant en evidance le plus court chemin 

pos=nx.spring_layout(G,seed=42)

#Dessinner le graphe
nx.draw(G,pos,with_labels=True,font_weight='bold')
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'))

#Mise en evidance
nx.draw_networkx_edges(G, 
                       pos, 
                       edgelist=[(leplus_court_chemin[i], leplus_court_chemin[i+1]) for i in range (len(leplus_court_chemin)-1)], edge_color='r',width=3)
plt.show()                                       
                                         