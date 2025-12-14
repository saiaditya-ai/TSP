import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import json
from algorithms.nearest_neighbour import nearest_neighbour
from algorithms.branch_and_bound import branch_and_bound
from algorithms.genetic_algorithm import genetic_algorithm
from algorithms.a_star import a_star_tsp

def load_data(path):
    with open(path) as f:
        return np.array(json.load(f)["cities"], dtype=float)
st.set_page_config(layout="wide")
st.title("TSP Simulator")
dataset=st.selectbox("Problem size",["5 cities (small)","10 cities","12 cities"])
alg_options=[]
if dataset=="5 cities (small)":
    alg_options=["Branch & Bound","Nearest Neighbour","A*"]
else:
    alg_options=["Nearest Neighbour","Genetic Algorithm"]
alg=st.selectbox("Algorithm",alg_options)
if dataset=="5 cities (small)":
    pts = load_data("data/cities_small.json")
elif dataset=="10 cities":
    pts = load_data("data/cities_10.json")
else:
    pts = load_data("data/cities_12.json")
if st.button("Run"):
    if alg=="Nearest Neighbour":
        tour,cost=nearest_neighbour(pts)
    elif alg=="Branch & Bound":
        tour,cost=branch_and_bound(pts)
    elif alg=="Genetic Algorithm":
        tour,cost=genetic_algorithm(pts,pop_size=100,gens=300,mut_rate=0.2)
    else:
        tour,cost=a_star_tsp(pts)
    fig,ax=plt.subplots(figsize=(6,4))
    ax.scatter(pts[:,0],pts[:,1])
    for i,txt in enumerate(range(len(pts))):
        ax.annotate(str(i),(pts[i,0],pts[i,1]))
    path=np.array([pts[i] for i in tour])
    ax.plot(path[:,0],path[:,1])
    plt.tight_layout()
    st.pyplot(fig)
    st.write("Tour",tour)
    st.write("Cost",float(cost))
