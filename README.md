# Subgraph Isomorphism

  

# Documentation

## Definitions

  
  

In the most general sense, an undirected graph can be defined as a triplet G = (V, E, h), where:

1) V is the set of vertices of the graph

2) E is the set of edges

3) h is a function E → {u, v} | u, v ∈ V
  

A graph H = (V, E) is a subgraph of graph G = (V, E) if the following holds:

1) The set of vertices of H is a subset of the vertices of G

2) The set of edges of H is a subset of the edges of G

3) The edges of H have both of their vertices in H

  

In graph theory, we say that two graphs G and H are isomorphic if there exists a bijective mapping F that assigns the vertices of graph G to the vertices of graph H, such that the structure of edges between vertices is preserved. This means that if there is an edge between two vertices x and y in graph G, there must also be an edge between vertices v and u in graph H.

  
  

## Problem Description

In theoretical computer science, the isomorphism problem is a computational task in which two graphs H and G are given as input, and it must be evaluated whether any subgraph of graph G is isomorphic to graph H.

  

## Parameters

  

The program selects parameters from the input file, which is in the `in` format (or another user-chosen format). This file contains various data that the program processes and uses for further calculations or operations. The parameters selected from the input file may look like this:

  

#### sample of valid Input
```python
4
4
0  2
0  3
2  3
3  1
3
3
0  1
0  2
2  1
```

Where we can interpret this as:

1) The number of vertices in graph G is given in the first line of the file

2) The number of edges in graph G is given in the second line

3) The edges in graph G are represented in the form (one edge per line):  
v1 (space) v2

4) The number of vertices in graph H

5) The number of edges in graph H

6) The edges in graph H  
v1 (space) v2

  

### Valid Input Requirements


he edges in both graphs (i.e., in points 3 and 6) must be labeled with digits from 0 to n-1, where n is the number of vertices in the graph. Any other labeling of vertices is invalid.

The number of vertices in graph G must be greater than or equal to the number of vertices in graph H. This is because logically, any subgraph of a smaller graph cannot be isomorphic to a graph with more vertices.

For both graphs, the following must hold: m ≤ n*(n-1)/2, where m is the number of edges and n is the number of vertices in the graph. This formula expresses the maximum number of edges that can exist in an undirected graph with n vertices. If we have n vertices, each pair of vertices can be connected by an edge. The total number of these possible edges is the combination of two vertices from n.
  
  

## Encoding

  

The problem is encoded as follows:
```bash

mapped_value  =  u  *  self.g_nodes  +  v  +  1

```
where:

- u is a vertex from graph H (the smaller graph)

- v is a vertex from graph G (the larger graph)

- ++1 is added to avoid zero-indexed variables  
self.g_nodes is the number of vertices in graph G

self.g_nodes is number of vertices in graph G

  
This encoding ensures a unique assignment of a propositional variable for a valid mapping of vertex u from H to vertex v from G.

  

## Constraints

  

1) Each vertex from graph H must be assigned to exactly one vertex from graph G

  

- Every vertex from graph H must be mapped to at least one vertex from graph G

∀ u∈ H, ∃ v ∈ G: f(u, v)

  

- Every vertex from graph H must be mapped to at most one vertex from graph G

∀ u∈ H, ∀ v₁, v₂ ∈ G, v₁!=v₂ : ¬f(u, v₁) ∨ ¬f(u, v₂)

  

2) No pair of vertices from graph H can be mapped to the same vertex from graph G

∀v ∈ G, ∀ u₁, u₂ ∈ H, u₁ ≠ u₂ : ¬f(u₁, v) ∨ ¬f(u₂, v)

  

3) If there is no edge between two vertices in graph G, then the vertices connected by an edge in graph H cannot be mapped to those vertices

∀(u₁, u₂) ∈ E(H), ∀(v₁, v₂) ∈ E(G) → ¬f(u₁, v₁) ∨ ¬f(u₂, v₂)

  

# User Documentation

  

To begin, create an input file named `input.in` (you can name the file anything, but later you will need to set the argument `-i`). Please carefully read the format and apply it to your input data.

Then, open the command line.

Navigate to the directory containing the application files using the command:

```bash

cd [directory]

```
After navigating to the correct directory, run the program.

To run the program, use the following command:

```python

subgraph_isomorphism.py [-h] [-i INPUT] [-o OUTPUT] [-s SOLVER] [-v {0,1}]

```

You can set the arguments as follows. Here is a description of the arguments and their default values:

```python

options:

-h, --help show this help message and  exit

-i INPUT, --input INPUT ; Vstupný súbor instance. ; Defaultná hodnota: input.in

-o OUTPUT, --output OUTPUT ; Výstupný CNF súbor. ; Defaultná hodnota: formula.cnf

-s SOLVER, --solver SOLVER ; SAT solver. ; Defaultná hodnota: glucose

-v {0,1}, --verb {0,1} ; Úroveň podrobnosti informácií Sat solvera.

```

  
  

## Output

  
  
  This is output for the given input earlier in the text:

```bash
c This is glucose 4.2.1 --  based on MiniSAT (Many thanks to MiniSAT team)
c
c | Preprocesing is fully done
c |  Eliminated clauses:           0.00 Mb                                                                |
c |                                                                                                       |
c last restart ## conflicts  :  0 0
s SATISFIABLE
v 1 -2 -3 -4 -5 -6 7 -8 -9 -10 -11 12 0


##################################################################
##################[ Human readable result ]#######################
##################################################################

Spracovaný model SAT solvera: [1, -2, -3, -4, -5, -6, 7, -8, -9, -10, -11, 12, 0]
Vertex 0 from the graph H is mapped to the vertex 0 of the graph G

Vertex 1 from the graph H is mapped to the vertex 2 of the graph G

Vertex 2 from the graph H is mapped to the vertex 3 of the graph G
```

  
  

In the output, we are interested in the text after the label "s":

SATISFIABLE/UNSATISFIABLE, which tells us whether we found a subgraph of graph G that is isomorphic to graph H (SATISFIABLE) or not (UNSATISFIABLE).

If the result is SATISFIABLE, the values of the vertices from graphs G and H that were mapped to each other will also be printed.

## Experiments
  Time was measured via the Glucose SAT solver, which displays real time and cpu time it took to produced an output.
  Experiments were on complete graph G.
    
  | Verices of G | Vertices of H | Edges of H   |Number of variables | Number of clauses|Time|
|  --------  |  -------  |  -------  |-------  |-------  |-------  |
| 250| 15 | 20 | 3750 |1120640|32.0656 s|
| 5| 2 | 1 | 10 | 42|0.00642085 s|
| 10| 5 | 8 | 50 |770|0.149788 s|
| 20| 15 | 18 | 300 |8745|0.26392 s|
| 50| 15 | 18 | 750 |46590|0.326042 s|
| 100| 20 | 40 | 2000 |320020|4.76311 s|

The experiments show that as the number of vertices and edges increases, the time required also increases significantly.



