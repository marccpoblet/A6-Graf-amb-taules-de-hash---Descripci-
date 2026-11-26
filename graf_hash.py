class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self._adj = {}
        self._num_edges = 0

        if ln is not None:
            for v in ln:
                self.insert_vertex(v)

        if lv is not None:
            if lp is not None:
                for (n1, n2), p in zip(lv, lp):
                    self.insert_edge(n1, n2, p)
            else:
                for n1, n2 in lv:
                    self.insert_edge(n1, n2, 1)

    def insert_vertex(self, x) -> None:
        if x not in self._adj:
            self._adj[x] = {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n1 not in self._adj:
            self._adj[n1] = {}
        if n2 not in self._adj:
            self._adj[n2] = {}

        if n2 not in self._adj[n1]:
            self._num_edges += 1

        self._adj[n1][n2] = p
        self._adj[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self._adj and n2 in self._adj[n1]:
            del self._adj[n1][n2]
            del self._adj[n2][n1]
            self._num_edges -= 1

    def remove_vertex(self, x) -> None:
        if x not in self._adj:
            res = self._adj[x]
            for v in list(res.keys()):
                del self._adj[v][x]
                self._num_edges -= 1
            del self._adj[x]

    def has_edge(self, n1, n2) -> bool:
        if n1 in self._adj and n2 in self._adj[n1]:
            return True
        return False

    def weight(self, n1, n2):
        if n1 in self._adj and n2 in self._adj[n1]:
            return self._adj[n1][n2]
        return None

    def degree(self, x) -> int:
        return len(self._adj[x])

    def num_vertices(self) -> int:
        return len(self._adj)

    def num_edges(self) -> int:
        return self._num_edges

    def vertices(self):
        return iter(self._adj.keys())

    def edges(self, x):
        return iter(self._adj[x].keys())


if __name__ == "__main__":
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
                 [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
                 [1585, 511])
    print(g.has_edge("Pl. Sants", "Sants Est."))  
    print(g.weight("Sants Est.", "Pl. Sants"))     
    print(g.degree("Pl. Sants"))                 

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")      
    print(g.weight("Esp.", "Hostafr."))          
    print(g.num_edges())                         
    print(sorted(g.edges("Hostafr.")))            

    g.remove_vertex("Pl. Sants")
    print(g.has_edge("Sants Est.", "Pl. Sants"))   
    print(g.num_edges())                         
    print(g.degree("Sants Est."))                  
    print(sorted(g.vertices()))                    
